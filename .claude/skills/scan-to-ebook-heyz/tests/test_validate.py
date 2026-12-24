import unittest, tempfile, json, hashlib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from validate_markdown_package import validate


class Test(unittest.TestCase):
    def test_preflight(self):
        with tempfile.TemporaryDirectory() as d:
            r = Path(d)
            def put(n, s):
                p = r / n
                p.write_text(s)
                return hashlib.sha256(p.read_bytes()).hexdigest()
            m = {
                'source': 'source.pdf',
                'sha256': put('source.pdf', 'fixture'),
                'page_count': 1,
                'pages': [{
                    'pdf_page': 1,
                    'printed_page': 'i',
                    'kind': 'content',
                    'evidence': 'page.png',
                    'evidence_sha256': put('page.png', 'fixture'),
                    'markdown': 'page.md',
                    'markdown_sha256': put('page.md', 'text'),
                }],
            }
            put('source_manifest.json', json.dumps(m))
            put('findings.json', '[]')
            self.assertEqual(validate(r), [])
            put('page.md', 'changed')
            self.assertTrue(validate(r))
            m['page_count'] = 2
            put('source_manifest.json', json.dumps(m))
            self.assertTrue(validate(r))


if __name__ == '__main__':
    unittest.main()
