#!/usr/bin/env python3
"""Convert a saved HTML capture to plain text (stdlib only)."""
import re
import sys
from html.parser import HTMLParser


class TextExtractor(HTMLParser):
    BLOCK = {
        "p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6",
        "section", "article", "header", "footer", "table", "ul", "ol",
    }
    SKIP = {"script", "style", "noscript", "svg"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip_depth += 1
        if tag in self.BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip_depth:
            self.skip_depth -= 1
        if tag in self.BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip_depth:
            self.parts.append(data)

    def text(self):
        raw = "".join(self.parts)
        lines = [re.sub(r"[ \t\xa0]+", " ", ln).strip() for ln in raw.splitlines()]
        out = []
        for ln in lines:
            if ln:
                out.append(ln)
        return "\n".join(out)


def main():
    for path in sys.argv[1:]:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            parser = TextExtractor()
            parser.feed(fh.read())
        print(f"===== {path} =====")
        print(parser.text())


if __name__ == "__main__":
    main()
