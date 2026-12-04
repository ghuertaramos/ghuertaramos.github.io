"""Check rendered bilingual pages using only the Python standard library."""
import argparse
import re
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.lang = None
        self.links = []
        self.ids = set()
        self.switch = {}
        self.feed(text)

    def handle_starttag(self, tag, attributes):
        a = dict(attributes)
        if tag == 'html':
            self.lang = a.get('lang')
        if 'id' in a:
            self.ids.add(a['id'])
        for key in ('href', 'src'):
            if key in a:
                self.links.append(a[key])
        if tag == 'a' and a.get('hreflang') in ('en', 'es'):
            self.switch[a['hreflang']] = a.get('href')


parser = argparse.ArgumentParser()
parser.add_argument('--baseurl', default='')
args = parser.parse_args()
root = Path('_site')
errors = []
warnings = set()


def target(url):
    parsed = urlsplit(unescape(url))
    if parsed.scheme not in ('', 'http', 'https'):
        return None
    if parsed.netloc and parsed.netloc != 'ghuertaramos.github.io':
        return None
    path = unquote(parsed.path)
    if not path.startswith('/'):
        return None
    if args.baseurl and path.startswith(args.baseurl + '/'):
        path = path[len(args.baseurl):]
    result = root / path.lstrip('/')
    # GitHub Pages resolves extensionless requests to existing .html files.
    if not result.exists() and result.with_suffix('.html').is_file():
        result = result.with_suffix('.html')
    if result.is_dir():
        result /= 'index.html'
    return result


def read_route(route):
    path = target(args.baseurl + route)
    assert path and path.is_file(), f'Missing route: {route}'
    return path.read_text(encoding='utf-8')


count = 0
spanish_routes = {}
for source in sorted(Path('_pages/es').glob('*.md')):
    raw = source.read_text(encoding='utf-8')
    front = raw.split('---', 2)[1]
    fields = dict(re.findall(r'^(permalink|translation_of):\s*[\"\']?([^\n\"\']+)', front, re.M))
    route, original = fields['permalink'], fields['translation_of']
    spanish_routes[original] = route
    text = read_route(route)
    english = read_route(original)
    page, en_page = Page(text), Page(english)
    assert page.lang == 'es', f'Incorrect language: {route}'
    assert en_page.lang == 'en', f'Changed English language: {original}'
    assert urlsplit(page.switch['en']).path == args.baseurl + original, route
    assert urlsplit(en_page.switch['es']).path == args.baseurl + route, original
    assert 'hreflang="es"' in english and 'hreflang="en"' in text, route
    assert 'Seeking postdoctoral opportunities' not in text + english, route
    for link in page.links:
        dest = target(link)
        if dest is not None and not dest.is_file():
            # Distinguish inherited template/example links from new route failures.
            inherited = any(target(old) == dest for old in en_page.links)
            message = f'{route}: {link}'
            if inherited:
                warnings.add(message)
            else:
                errors.append(message)
    for code, link in page.switch.items():
        assert target(link).is_file(), f'Broken {code} switch: {route}'
    count += 1

# The bibliography and archive must retain the same shared publications.
for route in ('/cv/', '/publications/'):
    en, es = read_route(route), read_route('/es' + route)
    for marker in ('class="pub-link"', '<li>'):
        if route == '/publications/' and marker == 'class="pub-link"':
            assert en.count(marker) == es.count(marker) > 0
    if route == '/cv/':
        bibliography = r'<ul class="bibliography">(.*?)</ul>'
        assert re.search(bibliography, en, re.S).group(1) == re.search(bibliography, es, re.S).group(1)

# Every detail view reads the optional Spanish excerpt or the English fallback.
for source in Path('_publications').iterdir():
    raw = source.read_text(encoding='utf-8')
    front = raw.split('---', 2)[1]
    permalink = re.search(r'^permalink:\s*(.+)$', front, re.M).group(1).strip('"\' ')
    match = re.search(r'^excerpt_es:\s*"(.*)"$', front, re.M)
    if not match or not match.group(1):
        match = re.search(r'^excerpt:\s*"(.*)"$', front, re.M)
    if match and permalink in spanish_routes:
        expected = unescape(re.sub('<[^>]+>', '', match.group(1)))
        rendered = unescape(re.sub('<[^>]+>', '', read_route(spanish_routes[permalink])))
        assert expected in rendered, f'Excerpt/fallback failed: {source}'

# A new publication never requires a duplicate Spanish record or detail page.
fixture = Path('_publications/bilingual-fallback-fixture.md')
if fixture.exists():
    for route in ('/publications/', '/es/publications/'):
        assert 'English-only fallback fixture.' in read_route(route)
        assert 'Bilingual fallback fixture' in read_route(route)
    fixture_page = Page(read_route('/publication/bilingual-fallback-fixture/'))
    assert urlsplit(fixture_page.switch['es']).path == args.baseurl + '/es/publications/'

# Check root-relative links and assets on all generated pages, including old URLs.
for path in root.rglob('*.html'):
    for link in Page(path.read_text(encoding='utf-8')).links:
        dest = target(link)
        if dest is not None and not dest.is_file():
            warnings.add(f'{path.relative_to(root)}: {link}')

print(f'PASS: {count} paired routes, EN/ES switches, shared bibliography, excerpts and fallback')
for warning in sorted(warnings):
    print('LEGACY/EXTERNAL-CONTENT LINK:', warning)
assert not errors, 'New broken links:\n' + '\n'.join(errors)
print(f'PASS: no new broken Spanish links ({len(warnings)} inherited link warnings)')
