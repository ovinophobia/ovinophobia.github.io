# 新建和修改前必读

- 每次新建栏目、列表页、文章，或修改布局样式前，必须先阅读根目录的 [STYLE_GUIDE.md](STYLE_GUIDE.md)，核对所属板块与页面层级，再查看其中指定的现有页面或模板。
- 不要把其他板块的卡片样式直接套用过来：紧凑卡片只用于课程和今日大学习；摄影与藏品使用普通卡片，歌词使用歌词卡片。不能因文章数量少或正文为空就改变卡片高度、列数或隐藏导航。
- 栏目列表可使用 `templates/list-standard.md`、`templates/list-compact.md`、`templates/list-empty.md`；具体用途以样式规范为准，复制后修改链接路径和文字。
- 用户调整样式后，同步更新 `STYLE_GUIDE.md` 和受影响的模板；若规则变化涉及本文件，也一并更新。先验证本地效果，只有用户要求提交时才提交、推送。

# 文章排版约定

- 文字、足迹、搬运下的非 `index.md` 文章必须在标题与正文之间保留 `.article-date` 日期行，使用 `templates/article-dated.md`；日期格式 `YYYY.MM.DD`，不加“写于”。文字、足迹由用户填写，搬运核对原文发布日期；无法核实或未发布时保留“日期待填写”，不猜测日期。具体样式及操作见 `STYLE_GUIDE.md` 的“文章日期”。
- 新建或修改文章时，文章末尾必须提供返回所属栏目列表的链接，并使用统一的 `article-backlink` 段落样式。栏目列表页如果已有返回上级页面的链接，也使用同一格式。
- 标准写法如下。链接文字与相对路径应按文章实际位置调整；属性行必须紧接链接行，中间不能有空行。

  ```markdown
  [返回栏目列表](index.md)
  { .article-backlink }
  ```

- `docs/stylesheets/extra.css` 中的 `.md-typeset .article-backlink` 统一提供上方细分隔线、链接上方间距、链接下方 `4rem` 的空白。不要再在这个返回区域前添加 `---`、`<hr>` 或多余空行来叠加分隔线和间距。
- 这条规则适用于课程文章、学习记录、文字、足迹、摄影、歌词以及以后新增的文章。站点主页和没有返回链接的栏目入口页不需要强行添加返回区域。
- 可以复制 `templates/article.md` 创建新文章；保留末尾返回区域并替换链接目标。
- 修改后运行 `.venv/Scripts/python.exe -m mkdocs build --strict`，确认返回链接能正确渲染且没有失效路径。

# 导航层级约定

- 主页和一级栏目入口（课程、一路走来、收藏、友链、留言板、关于）在页面 front matter 的 `hide` 列表中添加 `navigation`，隐藏左侧导航。收藏下设摄影、歌词、文女士、Y&M、藏品；一路走来下设今日大学习、文字、足迹、搬运。这些子栏目保留左侧导航。
- 进入二级分类列表或具体文章后保留左侧导航，不要在这些页面添加 `hide: navigation`。
- 顶部导航由 `overrides/main.html` 统一渲染，栏目来自 `mkdocs.yml` 的 `nav`。保持站点标识在左、一级栏目在右的单行布局，不再启用搜索框或第二排 tabs。

# 卡片文字约定

- “文字”的随笔、影视仅为筛选索引，文章仍平铺在 `journey/notes/`。分类设置、卡片标记和侧栏快捷入口遵循 `STYLE_GUIDE.md` 的“文字分类索引”，不创建新的子栏目。

- 栏目卡片只保留标题和简介，不单独添加底部的“浏览”“阅读”或类别提示行。歌词卡片将作品名或歌手名放在标题下方作为副标题，不使用统一的假名注音介绍。

# 链接打开方式

- 所有外部网站链接统一在新标签页打开，使用 `target="_blank"` 和 `rel="noopener noreferrer"`。规则由 `hooks/external_links.py` 在构建时自动应用，覆盖 Markdown、HTML 正文和主题模板生成的外链，新建文章无需逐条补属性。
- 以 `mkdocs.yml` 的 `site_url` 域名区分站内和外部网站，绝对地址指向本站的链接仍视为站内链接。站内导航、卡片、返回链接、页内目录及回到顶部保持原有打开方式，不给它们批量添加新标签页属性。
- 保留已有的 `nofollow` 等其他 rel 属性；邮件、电话等非网页协议链接不套用本规则。

# 评论约定

- 评论由 `overrides/partials/comments.html` 统一接入 Giscus，配置集中在 `mkdocs.yml` 的 `extra.giscus`，不在文章正文重复粘贴脚本。
- `course/`、`journey/`、`collection/` 下除 `index.md` 外的文章默认开启评论；栏目入口默认关闭。可在 front matter 中用 `comments: true` 开启或 `comments: false` 关闭。
- 留言板为 `docs/guestbook/index.md`，作为一级入口隐藏左侧导航，单独开启评论。
- 评论按页面路径关联 GitHub Discussions。修改已发布文章的路径时，须考虑原评论的关联，避免丢失评论入口。
- 收藏目录统一为 `docs/collection/`，照片目录为 `docs/imgs/collection/`。原艺术文章用 `comment_path` 保留原评论标识；`hooks/legacy_urls.py` 在构建时生成旧网址跳转，勿删除这些兼容设置。

# 发布约定

- Obsidian 仓库为 `docs/`；`docs/.obsidian/` 与 `docs/` 下各层级的 `.canvas` 白板仅在本地保留，由 `.gitignore` 和 `mkdocs.yml` 的 `exclude_docs` 分别排除提交及网站构建。不要删除本地管理文件或移除这些排除规则；普通 Markdown 文章与配图仍正常发布。

- 根目录 `source/` 是用户手动管理的原始素材区，必须由 `.gitignore` 忽略，不提交、移动或删除其中原稿。转写后的文章放进 `docs`，配图独立提取到 `docs/imgs/journey/` 对应文章的子文件夹，不让文章依赖 `source/`。

- 文件夹、导航或模板改动必须与相关配置、辅助文件一起提交，不能只提交 `docs`。使用 `scripts/upload.ps1` 中明确列出的网站文件范围，避免本地检查使用了尚未上传的配置而线上构建失败。
- 上传脚本提供 `-CheckOnly` 检查模式，只构建并列出相关改动，不暂存、提交或推送。更改脚本时应验证此模式，并保留原有“daily update / 自定义说明”选择。
- 推送成功与发布成功分开确认，不能将 `Everything up-to-date` 当成构建或发布成功。
