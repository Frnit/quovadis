"""Tarkista tai päivitä valitut lainaukset QV:n staattisessa HTML-tiedostossa."""
import argparse
from collections import Counter
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
import sys


class Article(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.quotes = {}
        self.current = None
        self.links = []
        self.list_depth = 0

    def handle_starttag(self, tag, attrs):
        info = dict(attrs)
        key = info.get("id") or ""
        self.ids[key] += 1
        if tag == "qv-index-placeholder":
            self.list_depth += 1
        if self.list_depth and tag == "a":
            href = info.get("href") or ""
            if not href.startswith("#lainaus-"):
                raise ValueError("Tarkista vanhan luettelon linkki " + href)
            self.links.append(href[1:])
        if self.current is not None:
            raise ValueError("Käytä sitaatin sisällä pelkkää tekstiä: " + self.current[0])
        if "data-quote-topic" in info or "data-quote-source" in info:
            if self.list_depth or tag != "span" or not re.fullmatch(r"lainaus-[\w-]+", key):
                raise ValueError("Tarkista sitaatin span ja tunniste: " + key)
            values = [(info.get(k) or "").strip() for k in
                      ("lang", "data-quote-topic", "data-quote-source")]
            if not all(values):
                raise ValueError("Kieli, tausta tai lähde puuttuu: " + key)
            self.current = (key, *values)
            self.words = []

    def handle_data(self, data):
        if self.current is not None:
            self.words.append(data)

    def handle_endtag(self, tag):
        if tag == "qv-index-placeholder":
            self.list_depth -= 1
        if self.current is None:
            return
        key, lang, topic, source = self.current
        quote = "".join(self.words).strip()
        if tag != "span" or not quote:
            raise ValueError("Virheellinen tai tyhjä lainaus: " + key)
        self.quotes[key] = (
            f'<li><a href="#{key}"><strong>{escape(topic)}</strong> '
            f'<span lang="{escape(lang)}">{escape(quote, quote=False)}</span> '
            f'<small>{escape(source)}</small></a></li>')
        self.current = None


def render(html):
    pattern = r"<summary\b[^>]*>\s*Lainausluettelo\s*</summary>\s*<ul\b[^>]*>(.*?)</ul>"
    matches = list(re.finditer(pattern, html, re.S | re.I))
    if len(matches) != 1:
        raise ValueError("Tarvitaan yksi Lainausluettelo ja sen ul-elementti.")
    match = matches[0]
    old = match[1]
    if re.search(r"<(?:ul|ol|script|details)\b|<!--", old, re.I):
        raise ValueError("Luettelossa on muuta sisältöä. Tarkista se käsin.")
    start, end = match.span(1)
    parser = Article()
    parser.feed(html[:start] + "<qv-index-placeholder>" + old
                + "</qv-index-placeholder>" + html[end:])
    parser.close()
    if parser.current or parser.list_depth or not parser.quotes:
        raise ValueError("Tarkista merkinnät. Luetteloa ei tyhjennetä automaattisesti.")
    if len(re.findall(r"<li\b", old, re.I)) != len(parser.links):
        raise ValueError("Tarkista luettelorivien linkit ennen päivitystä.")
    stale = set(parser.links) - parser.quotes.keys()
    if stale:
        raise ValueError("Tarkista poistuvat nostot ennen päivitystä: " + ", ".join(sorted(stale)))
    for key in parser.quotes:
        if parser.ids[key] != 1:
            raise ValueError("Tunniste esiintyy useasti: " + key)
    newline = "\r\n" if "\r\n" in html else "\n"
    indent = re.match(r"[ \t]*", html[html.rfind("\n", 0, match.start()) + 1:]).group()
    items = "".join(newline + indent + "  " + item for item in parser.quotes.values())
    return html[:start] + items + newline + indent + html[end:], len(parser.quotes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("--write", action="store_true", help="Päivitä luettelo työkopioon.")
    args = parser.parse_args()
    try:
        original = args.html.read_bytes()
        updated, count = render(original.decode("utf-8"))
        data = updated.encode("utf-8")
        if data == original:
            print(f"Luettelo on ajan tasalla. Lainauksia {count}.")
            return 0
        if not args.write:
            print("Luettelo vaatii päivityksen. Tarkista merkinnät ja käytä valitsinta --write.")
            return 1
        if args.html.read_bytes() != original:
            raise ValueError("Tiedosto muuttui tarkistuksen aikana.")
        args.html.write_bytes(data)
        print(f"Luettelo päivitetty. Lainauksia {count}.")
        return 0
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
