"""Parse the NYCPS 2026-2027 calendar table into structured rows."""
import html
import re
from html.parser import HTMLParser


class Table(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables = []
        self.depth = 0
        self.cur = None
        self.cell = None
        self.row = None

    def handle_starttag(self, tag, attrs):
        if tag == 'table':
            self.depth += 1
            if self.depth == 1:
                self.cur = []
                self.tables.append(self.cur)
        elif self.depth == 1 and tag == 'tr':
            self.row = []
            self.cur.append(self.row)
        elif self.depth == 1 and tag in ('td', 'th'):
            self.cell = []

    def handle_endtag(self, tag):
        if tag == 'table':
            self.depth -= 1
        elif self.depth == 1 and tag in ('td', 'th') and self.cell is not None:
            self.row.append(' '.join(''.join(self.cell).split()))
            self.cell = None
        elif self.depth == 1 and tag == 'tr':
            self.row = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)


src = open('/home/joe/repo_dev/coe-events/research/new-york/city/captures/nycps-2027/'
           'nycps-calendar-2026-2027.html', encoding='utf-8', errors='ignore').read()
p = Table()
p.feed(src)
print('tables', len(p.tables))
for i, t in enumerate(p.tables):
    print('--- table', i, 'rows', len(t))
    for r in t:
        print('   ', r)
