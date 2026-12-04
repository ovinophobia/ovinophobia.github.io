"""在生成页面时统一设置外链，保留站内导航和页内定位的原有行为。"""

from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re


class ExternalLinks(HTMLParser):
    def __init__(self, output, site_url):
        super().__init__(convert_charrefs=False)
        self.output = output
        self.site_host = urlsplit(site_url).hostname
        self.offsets = [0] + [match.end() for match in re.finditer("\n", output)]
        self.replacements = []
        self.feed(output)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        attributes = dict(attrs)
        href = (attributes.get("href") or "").strip()
        destination = urlsplit(href)
        if destination.scheme not in ("", "http", "https"):
            return
        if not destination.hostname or destination.hostname == self.site_host:
            return

        relations = (attributes.get("rel") or "").split()
        relations = [value for value in relations if value.lower() != "opener"]
        for value in ("noopener", "noreferrer"):
            if value not in relations:
                relations.append(value)
        attributes["target"] = "_blank"
        attributes["rel"] = " ".join(relations)
        rendered = " ".join(
            name if value is None else f'{name}="{escape(value, quote=True)}"'
            for name, value in attributes.items()
        )
        line, column = self.getpos()
        start = self.offsets[line - 1] + column
        self.replacements.append((start, start + len(self.get_starttag_text()), f"<a {rendered}>"))

    def result(self):
        result = self.output
        for start, end, replacement in reversed(self.replacements):
            result = result[:start] + replacement + result[end:]
        return result


def on_post_build(config):
    # 同时处理 404 页面及其他钩子生成的页面，不限于文章正文。
    for path in Path(config.site_dir).rglob("*.html"):
        output = path.read_text(encoding="utf-8")
        updated = ExternalLinks(output, config.site_url).result()
        if updated != output:
            path.write_text(updated, encoding="utf-8")
