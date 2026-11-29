"""Check built pages, local links/assets, feeds, and unpublished draft leakage."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree
import os

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / '_site'
BASE = os.environ.get('PAGES_BASE_PATH', '').rstrip('/')

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
    def handle_starttag(self, tag, attrs):
        self.urls.extend(value for key, value in attrs if key in ('href', 'src') and value)

errors = []
for page in OUTPUT.rglob('*.html'):
    parser = Links()
    parser.feed(page.read_text())
    for value in parser.urls:
        url = urlsplit(value)
        if url.scheme or url.netloc or not url.path:
            continue
        path = unquote(url.path)
        if path.startswith('/'):
            if BASE and not (path == BASE or path.startswith(BASE + '/')):
                errors.append(f'{page.relative_to(OUTPUT)}: missing base path: {path}')
                continue
            path = path[len(BASE):] if BASE else path
            target = OUTPUT / path.lstrip('/')
        else:
            target = page.parent / path
        if not target.exists():
            errors.append(f'{page.relative_to(OUTPUT)}: missing {value}')
for filename in ('feed.xml', 'sitemap.xml'):
    ElementTree.parse(OUTPUT / filename)
for private in ('_drafts', 'Gemfile', 'README.md', 'THEME.md', 'dist', 'build.py', '.openai'):
    if (OUTPUT / private).exists():
        errors.append(f'Unexpected published source: {private}')
assert not errors, '\n'.join(errors)
print(f'Checked {len(list(OUTPUT.rglob("*.html")))} pages, local links/assets, RSS and sitemap.')
