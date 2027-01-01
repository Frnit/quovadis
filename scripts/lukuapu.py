"""Tarkista tai päivitä QV:n lähteiden, termien ja väitetyyppien selitteet. Python 3."""
import argparse
import re
import sys
from html import escape
from html.parser import HTMLParser
from pathlib import Path

START = "<!-- lukuapu:alku -->"
END = "<!-- lukuapu:loppu -->"
CITATION = re.compile(r'<a class="citation" href="#ref-(\d+)">\[(\d+)\]</a>')
REFERENCE = re.compile(
    r'<li id="ref-(\d+)"[^>]*>\s*<span class="reference-id">\[(\d+)\]</span>\s*(.*?)</li>',
    re.S,
)
ROW = re.compile(
    r'<th scope="row">([A-Z0-9]+)</th>\s*<td lang="en" data-label="Täydellinen termi">'
    r'(.*?)</td>\s*<td data-label="Suomenkielinen selite">(.*?)</td>', re.S,
)
# Nämä lyhenteet määritellään artikkelissa sanastotaulukon ulkopuolella.
EXTRA = {
    "ASE": ("Availability, Sufficiency, Endurance",
            "Onko suorituskyky saatavilla ajoissa? Riittääkö se samanaikaisiin tehtäviin? "
            "Kuinka kauan toimintaa voidaan ylläpitää tai palauttaa vaaditulle tasolle?"),
    "DEAD": ("Destruction of Enemy Air Defences",
             "Vastustajan ilmapuolustuksen tuhoaminen. Artikkelissa käytetty analyyttinen termi."),
    "IADS": ("Integrated Air Defence System",
             "Integroitu ilmapuolustusjärjestelmä yhdistää sensorit, johtamisen, aseet ja tuen."),
    "ROE": ("Rules of Engagement", "Voimankäytön säännöt."),
}


def preview(key, title, body):
    return (
        f'  <aside class="window peek" popover id="apu-{key}" role="dialog" '
        f'aria-labelledby="nimi-{key}">\n'
        f'    <button type="button" popovertarget="apu-{key}" popovertargetaction="hide" '
        f'aria-label="Sulje" autofocus>×</button>\n'
        f'    <h2 id="nimi-{key}">{title}</h2>\n'
        f'    {body}\n  </aside>'
    )


def source_link(match):
    url, caption = match.groups()
    if caption.startswith("https://"):
        caption = "Avaa julkaisu ↗"
    return f'<a href="{url}" target="_blank" rel="noopener noreferrer">{caption}</a>'


class Terms(HTMLParser):
    """Merkitse lyhenne kerran kappaleessa. Älä koske sitaatteihin tai linkkeihin."""

    def __init__(self, source, terms):
        super().__init__(convert_charrefs=False)
        self.pattern = re.compile(r"\b(?:" + "|".join(map(re.escape, terms)) + r")\b")
        self.starts = [0] + [m.end() for m in re.finditer("\n", source)]
        self.skip = []
        self.seen = None
        self.used = set()
        self.edits = []

    def handle_starttag(self, tag, attrs):
        info = dict(attrs)
        if tag in {"a", "button", "q", "blockquote", "code", "nav", "figure", "table",
                   "details", "summary"} or (info.get("id") or "").startswith("lainaus-"):
            self.skip.append(tag)
        if tag == "p" and not self.skip:
            self.seen = set()

    def handle_endtag(self, tag):
        if self.skip and self.skip[-1] == tag:
            self.skip.pop()
        if tag == "p":
            self.seen = None

    def handle_data(self, data):
        if self.seen is None or self.skip:
            return
        line, column = self.getpos()
        offset = self.starts[line - 1] + column
        for match in self.pattern.finditer(data):
            word = match[0]
            if word in self.seen:
                continue
            self.seen.add(word)
            self.used.add(word)
            markup = (f'<button class="term" type="button" popovertarget="apu-{word}" '
                      f'aria-label="{word}, avaa selite">{word}</button>')
            self.edits.append((offset + match.start(), offset + match.end(), markup))


# Luokka kuvaa kappaletta. Usean väitteen kappaleessa jokainen tekstin
# kirjain selitetään erikseen, eikä kappaleen luokka korvaa yhtäkään niistä.
MARKS = {
    "H": ("evidence-observation", "Lähteestä johdettu havainto",
          "Mitä lähde kertoo? Havainto voi olla myös yhden osapuolen ilmoitus, jonka muut lähteet eivät ole vahvistaneet."),
    "A": ("author-assessment", "Kirjoittajan arvio",
          "Miten kirjoittaja tulkitsee tietoja? Arvio kertoo, millaisen merkityksen hän antaa havainnolle."),
    "P": ("analytical-inference", "Päätelmä",
          "Mitä edellä esitetyistä tiedoista seuraa? Päätelmä yhdistää havainnot perustelun avulla."),
    "Y": ("working-hypothesis", "Hypoteesi",
          "Mikä voisi selittää havainnon? Uusi näyttö voi tukea ehdotettua selitystä tai kumota sen."),
    "J": ("article-conclusion", "Johtopäätös",
          "Mihin tarkastelu päätyy? Johtopäätös kokoaa vastauksen käsiteltävään kysymykseen."),
}
# Vanhaa merkintää ei voi siirtää turvallisesti päättelemällä sen alaa.
# Historiikin kirjainluettelo (H, A, P, Y, J) saa jäädä.
OLD_MARK = re.compile(r"\([HAPYJ](?:\)|;|,\s*[a-zåäö])|\[[HAPYJ]\]|^\s*[HAPYJ]:")
SENTENCE_END = re.compile(r'[.!?][”»"]?(?:\s*\[\d+\])*\s*$')
BLOCKS = {"p", "li", "figcaption"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}


def mark_button(key):
    label = MARKS[key][1]
    return (f'<button class="e-mark" type="button" popovertarget="apu-merkki-{key}" '
            f'aria-label="{key} – {label}">{key}</button>')


class Marks(HTMLParser):
    """Luokka aloittaa väitteen. Sisarelementit span[data-mark] vaihtavat lajia."""

    def __init__(self, source):
        super().__init__()
        self.starts = [0] + [m.end() for m in re.finditer("\n", source)]
        self.blocks = []
        self.edits = []
        self.stack = []

    def fail(self, reason):
        raise ValueError(f"{reason} (rivi {self.getpos()[0]}).")

    def handle_starttag(self, tag, attrs):
        info = dict(attrs)
        classes = (info.get("class") or "").split()
        keys = [k for k, (name, _, _) in MARKS.items() if name in classes]
        # Nostojen laji ilmoitetaan sanallisesti koko noston otsakkeessa.
        if tag == "aside" and "callout" in classes and len(keys) == 1:
            keys = []
        if len(keys) > 1 or (keys and tag not in BLOCKS):
            self.fail("Anna yksi väiteluokka kullekin kappaleelle, luettelokohdalle tai kuvatekstille")
        if "e-mark" in classes or "e-inline" in classes:
            self.fail("Anna lukuavun muodostaa painikkeet")
        protected = (tag in {"button", "a", "q", "code", "blockquote"} or
                     (info.get("id") or "").startswith("lainaus-") or
                     bool(self.stack and self.stack[-1][1]))
        key = keys[0] if keys else None
        change = "data-mark" in info
        if change:
            key = info["data-mark"]
            if (tag != "span" or key not in MARKS or not self.blocks or
                    self.stack[-1][0] not in BLOCKS or not self.blocks[-1]["key"]):
                self.fail("Käytä span data-mark -merkintää suoraan luokitellussa tekstissä (H/A/P/Y/J)")
            block = self.blocks[-1]
            if key == block["key"]:
                self.fail("Jätä saman väitelajin toisto pois")
            if not SENTENCE_END.search(block["text"]):
                self.fail("Vaihda väitelajia vasta uuden virkkeen alussa")
            block.update(key=key, text="", closed=False)
        if tag in BLOCKS:
            self.blocks.append(dict(key=key, text="", closed=False))
        if key:
            if protected:
                self.fail("Pidä merkintä lainauksen ja linkin ulkopuolella")
            line, column = self.getpos()
            start = self.starts[line - 1] + column + len(self.get_starttag_text())
            self.edits.append((start, mark_button(key)))
        if tag not in VOID:
            self.stack.append((tag, protected, change))

    def handle_data(self, data):
        if not self.blocks or not data.strip():
            return
        block = self.blocks[-1]
        if block["closed"]:
            self.fail("Sisällytä koko väite viitteineen samaan data-mark-elementtiin")
        if not self.stack[-1][1] and OLD_MARK.search(data):
            self.fail("Korvaa vanha väitemerkintä luokalla tai virkkeen aloittavalla span data-mark -elementillä")
        block["text"] += data

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1][0] != tag:
            self.fail(f"Tarkista elementin {tag} rakenne")
        _, _, change = self.stack.pop()
        if change:
            if not self.blocks[-1]["text"].strip():
                self.fail("Väitemerkinnän jälkeen puuttuu teksti")
            self.blocks[-1]["closed"] = True
        if tag in BLOCKS:
            block = self.blocks.pop()
            if block["key"] and not block["text"].strip():
                self.fail("Väitemerkinnän jälkeen puuttuu teksti")


def mark_prose(page, boxes):
    for key, (_, label, detail) in MARKS.items():
        if (f"<b>{key}</b> {label}</span>" not in page or
                f"<dt>{key}</dt><dd>{label}</dd>" not in page):
            raise ValueError(f"Tarkista merkintä {key} lukuavaimessa ja seliteluettelossa.")
        boxes.append(preview(f"merkki-{key}", f"{key} – {label}", f"<p>{detail}</p>"))
    parser = Marks(page)
    parser.feed(page)
    parser.close()
    if parser.blocks or any(tag not in {"html", "body"} for tag, _, _ in parser.stack):
        raise ValueError("Tarkista merkintöjä ympäröivät HTML-elementit.")
    for i, markup in reversed(parser.edits):
        page = page[:i] + markup + page[i:]
    return page


def render(page):
    if page.count(START) != 1 or page.count(END) != 1:
        raise ValueError("Tarkista lukuavun aloitus- ja lopetusmerkinnät.")
    before, tail = page.split(START)
    _, after = tail.split(END)
    # Pura vain työkalun omat painikkeet. Säilytä lähdeankkurit ja ulkoasu.
    before = re.sub(r'<button class="e-mark" [^>]+>[HAPYJ]</button>', '', before)
    before = re.sub(r'<button class="e-mark e-inline" [^>]+>([HAPYJ])</button>', r'\1', before)
    before = re.sub(r'<button class="cite-open" [^>]+></button>', '', before)
    before = re.sub(r'<button class="term" [^>]+>([A-Z0-9]+)</button>', r'\1', before)
    refs = {}
    boxes = []
    for key, number, entry in REFERENCE.findall(before):
        if key in refs or int(key) != int(number):
            raise ValueError(f"Tarkista lähteen {key} numero ja tunniste.")
        refs[key] = number
        entry = re.sub(r'<a href="(https://[^"]+)">(.*?)</a>', source_link, entry)
        entry = entry.replace('</a> .', '</a>.')
        body = (f'<p>{entry}</p><a class="more" target="_blank" rel="noopener" '
                f'href="#ref-{key}">Lähdeluettelo uuteen välilehteen ↗</a>')
        boxes.append(preview(key, f"Lähde [{number}]", body))
    if not refs or len(refs) != before.count('<li id="ref-'):
        raise ValueError("Lähdeluettelon rakenne on muuttunut.")

    terms = dict(EXTRA)
    rows = ROW.findall(before)
    if not rows or len(rows) != before.count('data-label="Suomenkielinen selite"'):
        raise ValueError("Sanastotaulukon rakenne on muuttunut.")
    terms.update({key: (name, body) for key, name, body in rows})
    start, stop = before.index('<main '), before.index('<section id="lyhenteet"')
    prose = before[start:stop]
    parser = Terms(prose, terms)
    parser.feed(prose)
    parser.close()
    if parser.skip:
        raise ValueError("Sulkematon HTML-elementti tekstissä.")
    for i, j, markup in reversed(parser.edits):
        prose = prose[:i] + markup + prose[j:]
    before = before[:start] + prose + before[stop:]
    for key in sorted(parser.used):
        name, body = terms[key]
        boxes.append(preview(key, escape(key), f'<p lang="en">{name}</p><p>{body}</p>'))

    def cite(match):
        key, number = match.groups()
        if refs.get(key) != number:
            raise ValueError(f"Lähdeviite [{number}] ei vastaa lähdeluetteloa.")
        return (f'<button class="cite-open" type="button" popovertarget="apu-{key}" '
                f'aria-label="Avaa lähde {number}" data-ref="[{number}]"></button>' + match[0])

    before, count = CITATION.subn(cite, before)
    if count != before.count('class="citation"'):
        raise ValueError("Tarkista viitteiden merkintätapa.")
    before = mark_prose(before, boxes)
    return before + START + "\n" + "\n".join(boxes) + "\n  " + END + after


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('html', type=Path)
    parser.add_argument('--write', action='store_true', help='Päivitä työkopio.')
    args = parser.parse_args()
    try:
        raw = args.html.read_bytes()
        page = raw.decode("utf-8").replace("\r\n", "\n")
        result = render(page)
        if page == result:
            print("Lukuapu on ajan tasalla.")
            return 0
        if not args.write:
            print("Päivitä lukuapu valitsimella --write.")
            return 1
        if args.html.read_bytes() != raw:
            raise ValueError("Työkopio muuttui tarkistuksen aikana.")
        if b"\r\n" in raw:
            result = result.replace("\n", "\r\n")
        args.html.write_bytes(result.encode("utf-8"))
        print("Lukuapu päivitetty.")
        return 0
    except (OSError, ValueError) as err:
        print(err, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
