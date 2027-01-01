"""Aja repon juuresta komennolla python -m unittest discover -s scripts."""
import re
import unittest
from pathlib import Path

import lukuapu


class MarksTest(unittest.TestCase):
    def parse(self, html):
        parser = lukuapu.Marks(html)
        parser.feed(html)
        parser.close()
        self.assertFalse(parser.stack or parser.blocks)
        for pos, button in reversed(parser.edits):
            html = html[:pos] + button + html[pos:]
        return html

    def test_prefix(self):
        for tag in ("p", "li", "figcaption"):
            for key, (name, label, _) in lukuapu.MARKS.items():
                start = f'<{tag} class="{name}">'
                rest = f'<strong>Alku.</strong> Jatko.</{tag}>'
                result = self.parse(start + rest)
                self.assertEqual(result, start + lukuapu.mark_button(key) + rest)
                self.assertIn(f'aria-label="{key} – {label}"', result)

    def test_change_and_return(self):
        parts = [
            ('<p class="evidence-observation">', 'H', 'Tieto. <a href="#ref-001">[1]</a> '),
            ('<span data-mark="P">', 'P', 'Päätelmä. Toinen virke.</span>\n'),
            ('<span data-mark="H">', 'H', '<span id="lainaus-1">”Tieto.”</span></span></p>'),
        ]
        html = ''.join(start + rest for start, _, rest in parts)
        expected = ''.join(start + lukuapu.mark_button(key) + rest for start, key, rest in parts)
        self.assertEqual(self.parse(html), expected)

    def test_no_claim(self):
        html = ('<p>Siirtymä.<br/> <q>(A)</q> <span id="lainaus-2">(H)</span></p>'
                '<p>Historia (H, A, P, Y, J).</p>')
        self.assertEqual(self.parse(html), html)

    def test_invalid(self):
        change = '<span data-mark="P">Päätelmä.</span>'
        for body in ('Tieto. (H)', '[H] Tieto.', '<strong>H:</strong> Tieto.', 'Tieto. (H; tulkinta A)',
                     'Tieto. (Y, avoin)', 'Kesken ' + change, change,
                     'Tieto. ' + change * 2, 'Tieto. ' + change + ' Jatko.',
                     'Tieto. <span data-mark="P"></span>', 'Tieto. <span data-mark="X">X.</span>',
                     'Tieto. <a>' + change + '</a>', 'Tieto. <q>' + change + '</q>',
                     'Tieto. <span id="lainaus-1">' + change + '</span>'):
            with self.subTest(body=body), self.assertRaises(ValueError):
                self.parse(f'<p class="evidence-observation">{body}</p>')
        for html in ('<p>Tieto. ' + change + '</p>', '<div class="author-assessment">A.</div>',
                     '<li class="evidence-observation analytical-inference">Tieto.</li>'):
            with self.subTest(html=html), self.assertRaises(ValueError):
                self.parse(html)

    def test_article(self):
        page = (Path(__file__).resolve().parents[1] / 'index.html').read_text(encoding="utf-8")
        self.assertEqual(lukuapu.render(page), page)
        self.assertNotIn('e-inline', page)
        self.assertFalse(re.search(r'<span data-mark="([HAPYJ])">(?!<button class="e-mark")', page))
