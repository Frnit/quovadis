"""Tarkista tai päivitä QV:n lähteiden, termien ja väitetyyppien selitteet. Python 3."""
import argparse
import re
import sys
from dataclasses import dataclass
from html import escape, unescape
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


# Merkintä on aina väitteen alussa. Se koskee tekstiä seuraavaan merkintään
# tai kappaleen loppuun asti. Luokka tuottaa merkin kappaleen alkuun, jos
# tekstissä ei ole omia merkintöjä, kuten (H).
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
MARK_BLOCKS = {"p", "li", "figcaption", "td", "caption"}
MARK_TOKEN = re.compile(r"\(([HAPYJ])\) ?")
# Vanhat muodot, kuten (Y, avoin), (H; tulkinta A) ja P:. Ohita historiikin
# kirjainluettelo (H, A, P, Y, J).
OLD_TOKEN = re.compile(r"\([HAPYJ][,;] [a-zåäö]|\[[HAPYJ]\]|^\s*[HAPYJ]:")
# Virkkeen jälkeen voi olla lainausmerkki ja useita numeroituja lähdeviitteitä.
SENTENCE_END = re.compile(r'[.!?][”»")]*\s*(?:\[\d+\]\s*)*$')
# Näiden edellä merkintä on väitteen lopussa.
AFTER_CLAIM = re.compile(r'\s*(?:[.,:;)]|</|<a class="citation"|<button class="cite-open")')


def mark_button(key):
    label = MARKS[key][1]
    return (f'<button class="e-mark" type="button" popovertarget="apu-merkki-{key}" '
            f'aria-label="{key} – {label}">{key}</button>')


@dataclass
class MarkBlock:
    tag: str
    start: int
    key: str
    marked: bool = False
    text: str = ""  # Näkyvä teksti alusta tai edellisestä merkistä viitteineen.

    def begin_claim(self, key, line):
        if self.tag != "caption":
            if not self.marked:
                if self.text.strip():
                    raise ValueError(f"Siirrä ensimmäinen merkintä tekstin alkuun rivillä {line}.")
                if not self.key:
                    raise ValueError(f"Lisää merkintää ({key}) vastaava luokka rivillä {line}.")
                if key != self.key:
                    raise ValueError(f"Ensimmäinen merkintä ({key}) ei vastaa luokkaa "
                                     f"{MARKS[self.key][0]} rivillä {line}.")
            elif not SENTENCE_END.search(self.text):
                raise ValueError(f"Aloita uusi virke merkinnästä ({key}) rivillä {line}.")
        if self.marked and not self.text.strip():
            raise ValueError(f"Kahden merkinnän välistä puuttuu väite rivillä {line}.")
        self.marked = True
        self.text = ""


class Marks(HTMLParser):
    """Tarkista luokat ja merkintöjen paikat väitteiden alussa."""

    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.starts = [0] + [m.end() for m in re.finditer("\n", source)]
        self.blocks = []
        self.edits = []
        self.skip = []

    def source_offset(self):
        line, column = self.getpos()
        return self.starts[line - 1] + column

    def handle_starttag(self, tag, attrs):
        info = dict(attrs)
        if (tag in {"button", "a", "q", "code", "blockquote"} or
                (info.get("id") or "").startswith("lainaus-") or
                (self.skip and self.skip[-1] == tag)):
            self.skip.append(tag)
        classes = (info.get("class") or "").split()
        if "data-mark" in info or "e-inline" in classes:
            raise ValueError(f"Käytä merkintää (H), (A), (P), (Y) tai (J) rivillä {self.getpos()[0]}.")
        keys = [k for k, (name, _, _) in MARKS.items() if name in classes]
        if len(keys) > 1 or (keys and tag == "div"):
            raise ValueError(f"Anna luokka kullekin kappaleelle erikseen rivillä {self.getpos()[0]}.")
        if tag in MARK_BLOCKS:
            start = self.source_offset() + len(self.get_starttag_text())
            self.blocks.append(MarkBlock(tag, start, keys[0] if keys else ""))

    def handle_entityref(self, name):
        if self.blocks:
            self.blocks[-1].text += unescape(f"&{name};")

    def handle_charref(self, name):
        self.handle_entityref("#" + name)

    def handle_data(self, data):
        if not self.blocks:
            return
        block = self.blocks[-1]
        # Linkin, sitaatin tai termipainikkeen teksti vaikuttaa virkkeen rajaan,
        # vaikka sen sisältä ei poimita merkintöjä.
        if self.skip:
            block.text += data
            return
        line = self.getpos()[0]
        if OLD_TOKEN.search(data):
            raise ValueError(f"Kirjoita merkintä väitteen alkuun muodossa (H) rivillä {line}.")
        offset = self.source_offset()
        previous = 0
        for match in MARK_TOKEN.finditer(data):
            key = match[1]
            block.text += data[previous:match.start()]
            previous = match.end()
            pos, stop = offset + match.start(), offset + match.end()
            mark_line = line + data.count("\n", 0, match.start())
            if AFTER_CLAIM.match(self.source, stop):
                raise ValueError(f"Siirrä merkintä ({key}) väitteen alkuun rivillä {mark_line}.")
            block.begin_claim(key, mark_line)
            # Pidä merkki samalla rivillä väitteen ensimmäisen sanan kanssa.
            self.edits.append((pos, stop, f'<span class="e-claim">{mark_button(key)}&nbsp;</span>'))
        block.text += data[previous:]

    def handle_endtag(self, tag):
        if self.skip and self.skip[-1] == tag:
            self.skip.pop()
        if tag not in MARK_BLOCKS:
            return
        if not self.blocks or self.blocks[-1].tag != tag:
            raise ValueError(f"Tarkista elementin {tag} rakenne rivillä {self.getpos()[0]}.")
        block = self.blocks.pop()
        if block.marked and not block.text.strip():
            raise ValueError(f"Merkinnän jälkeen puuttuu väite rivillä {self.getpos()[0]}.")
        if block.key and not block.marked:
            self.edits.append((block.start, block.start, mark_button(block.key)))


def mark_prose(page, boxes):
    for key, (_, label, detail) in MARKS.items():
        if (f"<b>{key}</b> {label}</span>" not in page or
                f"<dt>{key}</dt><dd>{label}</dd>" not in page):
            raise ValueError(f"Tarkista merkintä {key} lukuavaimessa ja seliteluettelossa.")
        boxes.append(preview(f"merkki-{key}", f"{key} – {label}", f"<p>{detail}</p>"))
    # Johdannossa esitellään kirjaimet, varsinainen luokittelu alkaa avauksesta.
    start = page.index('<section id="opening"')
    parser = Marks(page)
    parser.feed(re.sub(r"[^\n]", " ", page[:start]) + page[start:])
    parser.close()
    if parser.blocks or parser.skip:
        raise ValueError("Tarkista merkintöjä ympäröivät HTML-elementit.")
    for i, j, markup in sorted(parser.edits, reverse=True):
        page = page[:i] + markup + page[j:]
    return page


def render(page):
    if page.count(START) != 1 or page.count(END) != 1:
        raise ValueError("Tarkista lukuavun aloitus- ja lopetusmerkinnät.")
    before, tail = page.split(START)
    _, after = tail.split(END)
    # Pura vain työkalun omat painikkeet. Säilytä lähdeankkurit ja ulkoasu.
    before = re.sub(r'<span class="e-claim"><button [^>]+>([HAPYJ])</button>&nbsp;</span>',
                    r'(\1) ', before)
    before = re.sub(r'<button class="e-mark" [^>]+>[HAPYJ]</button>', '', before)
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
