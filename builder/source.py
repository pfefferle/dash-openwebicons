"""The cheat sheet of the OpenWeb Icons."""

import json, re, subprocess
from html import escape
from urllib.parse import quote
from .common import Page, cached, clone, read, retry

DOCSET = 'openwebicons'
TITLE = 'OpenWeb Icons'
REPOSITORY = 'https://github.com/pfefferle/openwebicons.git'
URL = 'https://pfefferle.dev/openwebicons/'
FONTS = ['eot', 'svg', 'ttf', 'woff', 'woff2']


def latest_version():
    command = ['git', 'ls-remote', '--tags', '--refs', REPOSITORY]
    output = retry(REPOSITORY, lambda: subprocess.run(command, check=True, timeout=60, capture_output=True, text=True).stdout)
    versions = re.findall(r'refs/tags/(\d+\.\d+\.\d+)$', output, re.M)
    if not versions:
        raise SystemExit('no version found')
    return max(versions, key=lambda version: [int(part) for part in version.split('.')])


def download():
    version = latest_version()
    clone(REPOSITORY, 'openwebicons', options=['--branch', version])
    print('OpenWeb Icons', version)


def load():
    # the stylesheet has all icons, the JSON file only their labels
    classes = re.findall(r'^\.openwebicons-([\w-]+):before', read('openwebicons', 'css', 'openwebicons.css'), re.M)
    if not classes:
        raise SystemExit('no icons found')
    data = json.loads(read('openwebicons', 'icons.json'))
    labels = {name: icon['label'] for group in ('icons', 'aliases', 'compositions') for name, icon in data[group].items()}
    colored = [name[:-len('-colored')] for name in classes if name.endswith('-colored')]
    plain = [name for name in classes if not name.endswith('-colored')]

    page = Page('index.html', TITLE, URL, '')
    page.entries.append((TITLE, 'Category', 'index.html'))
    anchors, body = [], ''
    for number, (category, names, suffix) in enumerate((('Monochrome Icons', plain, ''), ('Colored Icons', colored, '-colored')), 1):
        # these anchors are the table of contents of a Dash cheat sheet
        anchor = '//dash_ref/Category/%s/%d' % (category, number)
        anchors.append(anchor)
        page.entries.append((category, 'Category', 'index.html#' + quote(anchor)))
        body += '<section class="category"><h2 id="%s">%s</h2><table>' % (anchor, category)
        for name in names:
            anchor = '//dash_ref_%s/Entry/%s/0' % (category, name)
            anchors.append(anchor)
            css = 'openwebicons-%s%s' % (name, suffix)
            page.entries += [(css, 'Command', 'index.html#' + quote(anchor)), (name, 'Entry', 'index.html#' + quote(anchor))]
            html = '<i class="%s"></i>' % css
            body += '<tr id="%s"><td class="icon">%s</td><td>%s</td><td><code>%s</code></td><td><code>%s</code></td></tr>' % (
                anchor, html, escape(labels.get(name, name)), css, escape(html))
        body += '</table></section>'
    page.html = ('<!DOCTYPE html>\n<!-- Online page at %s -->\n<html><head><meta charset="utf-8"><title>%s</title>'
                 '<link rel="stylesheet" href="assets/css/openwebicons.css"><link rel="stylesheet" href="style.css">%s</head>'
                 '<body><h1>%s</h1>%s<footer>OpenWeb Icons by Matthias Pfefferle, <a href="%s">%s</a></footer></body></html>') % (
        URL, TITLE, ''.join('<link href="%s">' % anchor for anchor in anchors), TITLE, body, URL, URL)
    page.files['assets/css/openwebicons.css'] = cached('openwebicons', 'css', 'openwebicons.css')
    for extension in FONTS:
        page.files['assets/font/openwebicons.' + extension] = cached('openwebicons', 'font', 'openwebicons.' + extension)
    return [page]
