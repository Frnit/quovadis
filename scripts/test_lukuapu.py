"""Aja repon juuresta komennolla python -m unittest discover -s scripts."""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import lukuapu


ROOT = Path(__file__).resolve().parents[1]
PAGE = (ROOT / 'index.html').read_text(encoding='utf-8')


class ClaimTests(unittest.TestCase):
    def render(self, fragment):
        """Käytä artikkelin oikeaa lukuavainta ja lähdeluetteloa."""
        marker = '<!-- test -->'
        start = PAGE.index('>', PAGE.index('<section id="opening"')) + 1
        page = PAGE[:start] + marker + fragment + marker + PAGE[start:]
        result = lukuapu.render(page)
        self.assertEqual(lukuapu.render(result), result)
        return result.split(marker)[1]

    def assert_marks(self, fragment, expected):
        result = self.render(fragment)
        keys = re.findall(r'popovertarget="apu-merkki-([HAPYJ])"', result)
        self.assertEqual(''.join(keys), expected)
        return result

    def test_article(self):
        self.assertEqual(lukuapu.render(PAGE), PAGE)

    def test_automatic_prefixes_and_nested_blocks(self):
        self.assert_marks(
            '<ol><li class="author-assessment">Arvio.'
            '<p class="analytical-inference">Päätelmä.</p></li></ol>'
            '<figure><figcaption class="working-hypothesis">Oletus.</figcaption></figure>'
            '<table><tr><td class="evidence-observation">Tieto.</td></tr></table>'
            '<p class="article-conclusion">Vastaus.</p>', 'APYHJ')

    def test_explicit_marks_after_references(self):
        result = self.assert_marks(
            '<p class="evidence-observation">\n (H) <strong>Suomi.</strong> Tieto. '
            '<a class="citation" href="#ref-074">[74]</a> '
            '<a class="citation" href="#ref-075">[75]</a>\n'
            '(A) Arvio. (H) Toinen tieto. (H) Kolmas tieto.</p>', 'HAHH')
        self.assertEqual(result.count('class="e-claim"'), 4)
        self.assertIn('href="#ref-075"', result)

    def test_caption_can_explain_several_labels(self):
        self.assert_marks('<table><caption>FIG. (A) Jaksotus ja (Y) kehityskulut.'
                          '</caption></table>', 'AY')

    def test_protected_text(self):
        self.assert_marks(
            '<p><a href="#opening">(A)</a> <q>(P)</q> <code>(Y)</code> '
            '<span id="lainaus-test"><span>Alku</span> (J)</span></p>'
            '<p>Historia (H, A, P, Y, J).</p>', '')

    def test_later_matching_mark_is_not_enough(self):
        for tag in ('p', 'li', 'td', 'figcaption'):
            with self.subTest(tag=tag), self.assertRaisesRegex(ValueError, 'Ensimmäinen merkintä'):
                self.render(f'<{tag} class="analytical-inference">(A) Arvio. (P) Päätelmä.</{tag}>')

    def test_unmarked_opening(self):
        for prefix in ('Johdanto. ', '<strong>Johdanto.</strong> ',
                       '<a href="#opening">Linkki</a> ', 'ISR ', '&#65; '):
            with self.subTest(prefix=prefix), self.assertRaisesRegex(ValueError, 'tekstin alkuun'):
                self.render(f'<p class="author-assessment">{prefix}(A) Arvio.</p>')

    def test_invalid_claims(self):
        for body in ('Tieto. (H)', 'H: Tieto.', '[H] Tieto.', '(H; tulkinta A) Tieto.',
                     '(H) Kesken (P) virkettä.', '(H) (P) Päätelmä.', '(H) <em></em>',
                     'Tieto. <span data-mark="P">Päätelmä.</span>'):
            with self.subTest(body=body), self.assertRaises(ValueError):
                self.render(f'<p class="evidence-observation">{body}</p>')
        with self.assertRaises(ValueError):
            self.render('<p>(H) Luokka puuttuu.</p>')

    def test_write_stops_on_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'index.html'
            fragment = '<p class="working-hypothesis">(A) Arvio. (Y) Oletus.</p>'
            data = PAGE.replace('</main>', fragment + '</main>', 1).encode('utf-8')
            path.write_bytes(data)
            result = subprocess.run(
                [sys.executable, '-B', '-X', 'utf8', str(ROOT / 'scripts/lukuapu.py'),
                 str(path), '--write'], capture_output=True, encoding='utf-8')
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn('Ensimmäinen merkintä', result.stderr)
            self.assertEqual(path.read_bytes(), data)
