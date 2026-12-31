"""python3 -m unittest discover -s site/tests   (offline; writes only to a temporary folder)"""
import json
from pathlib import Path
import sys
import tempfile
import unittest
import xml.dom.minidom

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_site as b  # noqa: E402


class BuiltSite(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out = Path(self.tmp.name) / 'site'
        b.copy_tree(self.out)
        b.add_head_tags(self.out)
        b.write_crawler_files(self.out)

    def edit(self, name, old, new):
        path = self.out / name
        text = path.read_text(encoding='utf-8')
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding='utf-8')

    def link_problems(self):
        return b.check_links(self.out)[0]

    def test_clean_build_has_no_problems(self):
        self.assertEqual(self.link_problems() + b.check_pages(self.out) + b.check_counts(self.out), [])

    def test_broken_file_anchor_and_letter_case_are_caught(self):
        self.edit('index.html', 'href="llm.txt"', 'href="LLM.txt"')
        self.edit('index.html', 'href="#scenes"', 'href="#scene"')
        self.edit('updates/2026-12-10-paper-b.html', '../index.html#pipeline', '../index.html#pipelines')
        found = '\n'.join(self.link_problems())
        for ref in ('LLM.txt', '#scene', '#pipelines'):
            self.assertIn(ref, found)

    def test_simulators_are_checked_too(self):
        page = 'visualizations/mobius_screw_framing_transformer.html'
        self.edit(page, '../index.html', '../home.html')
        self.assertTrue(any('../home.html' in p for p in self.link_problems()))

    def test_missing_data_target_is_caught_even_if_assets_has_the_name(self):
        path = self.out / 'data' / 'timeline.json'
        data = json.loads(path.read_text())
        data['events'][0]['pdf'] = 'critical-seam.svg'
        path.write_text(json.dumps(data))
        self.assertTrue(self.link_problems())

    def test_code_from_another_site_is_caught(self):
        self.edit('visualizations/acs_q_plane_confinement_simulator.html',
                  '../vendor/three/three.module.js', 'https://cdn.example/three.js')
        self.assertTrue(any('another site' in p for p in b.check_pages(self.out)))

    def test_library_counts_follow_the_catalogue(self):
        self.edit('index.html', 'Methodology (5)', 'Methodology (6)')
        self.assertTrue(b.check_counts(self.out))

    def test_every_page_has_its_own_address_and_valid_structured_data(self):
        sitemap = xml.dom.minidom.parse(str(self.out / 'sitemap.xml'))
        listed = [n.firstChild.data for n in sitemap.getElementsByTagName('loc')]
        self.assertEqual(len(listed), len(set(listed)))
        for path in b.html_pages(self.out):
            page = path.read_text(encoding='utf-8')
            if path.name == '404.html':
                self.assertNotIn('{{', page)
                continue
            url = b.page_url(path.relative_to(self.out))
            self.assertIn(url, listed)
            self.assertEqual(page.count(f'<link rel="canonical" href="{url}">'), 1)
            data = json.loads(b.head_field(page, r'ld\+json">(.*?)</script>'))
            self.assertEqual(data['url'], url)
        self.assertIn(f'{b.SITE_URL}/sitemap.xml', (self.out / 'robots.txt').read_text())

    def test_moving_the_site_is_one_setting(self):
        old, b.SITE_URL = b.SITE_URL, 'https://acs.example.org'
        self.addCleanup(setattr, b, 'SITE_URL', old)
        b.copy_tree(self.out)
        b.add_head_tags(self.out)
        b.write_crawler_files(self.out)
        for path in self.out.rglob('*.html'):
            self.assertNotIn('github.io', path.read_text(encoding='utf-8'), path)
        self.assertNotIn('github.io', (self.out / 'sitemap.xml').read_text())
        self.assertIn('href="/#library"', (self.out / '404.html').read_text())
        self.assertEqual(self.link_problems(), [])


if __name__ == '__main__':
    unittest.main()
