"""Regression tests for URL mapping, drafts and future-page sitemap discovery."""
import sys
from pathlib import Path
import tempfile
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from build_seo import BASE, canonical, generated_files, indexable, render

HTML = '<html><head><title>A &amp; B</title><meta name="description" content="A useful project."/></head><body><h1>Project</h1></body></html>'

class SEOTests(unittest.TestCase):
    def test_directory_canonicals_and_case(self):
        root = Path('/tmp/site')
        for path, suffix in [('index.html', ''), ('projects/myindex.html', 'projects/myindex.html'), ('projects/index.html', 'projects/'), ('projects/EcomTelemetry-App.html', 'projects/EcomTelemetry-App.html')]:
            self.assertEqual(canonical(root / path, root), BASE + suffix)

    def test_render_is_idempotent_and_preserves_body(self):
        output = render(HTML, BASE)
        self.assertEqual(render(output, BASE), output)
        self.assertEqual(output.split('<body>')[1], HTML.split('<body>')[1])
        self.assertIn('content="A &amp; B"', output)

    def test_noindex_and_draft_exclusion(self):
        for exclusion in ['<meta name="robots" content="noindex, follow">', '<meta name="googlebot" content="NONE">', '<!-- DRAFT: Write evidence -->']:
            self.assertFalse(indexable(HTML.replace('</head>', exclusion + '</head>')))
        self.assertTrue(indexable(HTML))

    def test_future_pages_and_exclusions(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name, content in {'_includes/home.template': HTML, '_includes/about.html': HTML,
                                  'index.html': HTML, 'projects/new.html': HTML,
                                  'projects/draft.html': HTML + '<!-- DRAFT: incomplete -->',
                                  'google-token.html': 'google-site-verification: token',
                                  'docs/example.html': HTML}.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content)
            output = generated_files(root)
            sitemap = output[root / 'sitemap.xml']
            self.assertIn(BASE + 'projects/new.html', sitemap)
            for excluded in ['draft.html', 'google-token', '_includes', 'docs/']:
                self.assertNotIn(excluded, sitemap)

    def test_copying_shell_replaces_previous_canonical(self):
        output = render(render(HTML, BASE + 'projects/original.html'), BASE + 'projects/entry.html')
        self.assertNotIn('projects/original.html', output)
        self.assertIn('projects/entry.html', output)

if __name__ == '__main__':
    unittest.main()
