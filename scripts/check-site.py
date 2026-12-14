"""Check generated pages, search metadata and internal links before deployment."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json

root = Path('public')
required = ['index.html', '404.html', 'sitemap.xml', 'robots.txt', 'index.xml', 'index.json',
            '_headers', 'assets/site.css', 'assets/site.js', 'tentang/index.html',
            'kontak/index.html', 'privasi/index.html', 'ketentuan/index.html', 'disclaimer/index.html', 'redaksi/index.html', 'riwayat/index.html', 'assets/theme.js']
for name in required:
    assert (root / name).is_file(), f'Missing output: {name}'
items = json.loads((root / 'index.json').read_text())
assert len(items) >= 6
assert len({x['url'] for x in items}) == len(items)

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ('href', 'src'):
            url = attrs.get(key, '')
            if url.startswith('/') and not url.startswith('//'):
                self.paths.append(unquote(urlsplit(url).path).lstrip('/'))

pages = list(root.rglob('*.html'))
for file in pages:
    text = file.read_text()
    assert '<html lang="id"' in text or '<html lang=id' in text, file
    assert '<title>' in text, file
    parser = Links()
    parser.feed(text)
    for path in parser.paths:
        destination = root / path
        assert destination.is_file() or (destination / 'index.html').is_file(), (file, path)
print(f'PASS: {len(pages)} HTML pages, {len(items)} guides; required output and internal links valid.')
