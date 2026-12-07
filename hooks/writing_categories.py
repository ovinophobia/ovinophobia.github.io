"""Add category shortcuts to Writing navigation without creating sub-sections."""

from mkdocs.structure.nav import Link


def on_nav(nav, config, files):
    def visit(items):
        for item in items:
            if not item.children:
                continue
            index = next(
                (child for child in item.children
                 if child.is_page and child.file.src_uri == "journey/notes/index.md"),
                None,
            )
            if index:
                shortcuts = []
                for category in config.extra["writing_categories"]:
                    link = Link(category["title"], index.url + "#" + category["id"])
                    link.parent = item
                    shortcuts.append(link)
                item.children[1:1] = shortcuts
            else:
                visit(item.children)

    visit(nav.items)
    return nav
