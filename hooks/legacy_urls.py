"""为改名之前的公开文章网址保留跳转，不保留旧的源文件目录。"""

from html import escape
from pathlib import Path
from posixpath import relpath


def on_post_build(config):
    site_dir = Path(config.site_dir)
    # 只兼容改名前已发布的页面，新建栏目使用 collection 下的网址。
    pages = [
        "index.html",
        "photography/index.html",
        "lyrics/index.html",
        *(f"photography/photo-{number:02d}/index.html" for number in range(1, 5)),
        *(f"lyrics/{name}/index.html" for name in (
            "god-knows", "kimi-ga-ireba", "stay-with-me",
            "toki-no-nagare-ni-mi-wo-makase",
        )),
    ]
    for page in pages:
        target = site_dir / "collection" / page
        if not target.is_file():
            continue
        old_page = site_dir / "art" / page
        old_page.parent.mkdir(parents=True, exist_ok=True)
        destination = relpath(target.parent.as_posix(), old_page.parent.as_posix()) + "/"
        url = escape(destination, quote=True)
        old_page.write_text(
            '<!doctype html><html lang="zh"><head><meta charset="utf-8">'
            f'<meta http-equiv="refresh" content="0; url={url}">'
            '<meta name="robots" content="noindex">'
            '<title>页面已迁移</title></head><body>'
            f'<p>页面已迁移到收藏栏目。<a href="{url}">前往新页面</a></p>'
            '</body></html>',
            encoding="utf-8",
        )
