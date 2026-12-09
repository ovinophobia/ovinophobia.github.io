# srx 个人网站使用说明

这是一个使用 MkDocs 和 Material 主题制作的中文个人网站。

## 打开本地预览

1. 在文件资源管理器中打开 `D:\MY-website` 文件夹。
2. 双击 `start-preview.cmd`。如果文件扩展名被隐藏，看到的名称可能是 `start-preview`。
3. 等窗口显示 `Serving on http://127.0.0.1:8000/`，在浏览器地址栏输入 `http://127.0.0.1:8000/`，按回车。
4. 预览期间保持命令窗口打开。停止预览时，点一下命令窗口，按 `Ctrl+C`；若询问是否终止，输入 `Y` 并按回车。

如果已有预览在运行，直接打开网址即可，不需要重复双击。这个地址是本机预览地址，尚未发布到互联网。

## 使用 Obsidian 管理文章

在 Obsidian 中将 `D:\MY-website\docs` 作为仓库打开，直接编辑现有 Markdown 文件。文章和栏目已添加 `aliases` 别名，可以按 `Ctrl+O` 输入中文标题或“文字首页”“摄影列表”等名称定位页面；新建文章时可在原有 front matter 中补充别名。

`docs/.obsidian/` 保存本地设置、书签、关系图谱和工作区配置；`docs/` 内各层级的 `.canvas` 白板文件也仅在本地使用。这两类文件已由 `.gitignore` 排除上传，并由 `mkdocs.yml` 的 `exclude_docs` 排除网站构建。无需移动或删除它们，普通文章和配图继续正常上传、发布。

仅供管理的普通 `.md` 笔记不在上述排除范围内，放入 `docs/` 仍会参与构建；新增这类笔记前需单独规划排除目录。文章中的站内链接继续使用标准 Markdown 格式，保留既有文件路径和评论配置。

## 修改内容

全站外部网站链接已统一为新标签页打开，规则在构建时自动应用，今后新增外链也会生效。站内导航、文章卡片、返回链接和页内目录保持原有打开方式，无需手工逐条设置。

根目录 `source/` 用于手动存放、删除原始素材，已加入 Git 忽略规则，不会上传。两篇 Word 原稿已转写为 `docs/journey/notes/bu-mian-ri.md` 和 `docs/journey/notes/feng-sheng.md`，配图分别保存在 `docs/imgs/journey/bu-mian-ri/`、`docs/imgs/journey/feng-sheng/`。删除本地原稿不会影响已转写的网页和配图。

新建栏目或文章前，先阅读根目录的 [网站样式规范](STYLE_GUIDE.md)。其中列出了各板块的卡片高度、列数、导航、留白、图片和评论约定；`AGENTS.md` 也已要求每次新建前先查看。普通列表、紧凑列表、空栏目分别提供 `templates/list-standard.md`、`templates/list-compact.md`、`templates/list-empty.md` 模板。

用文本编辑器打开下面的文件，修改文字并保存；预览通常会自动刷新。

| 想修改的内容 | 对应文件 |
| --- | --- |
| 网站名称、导航和主题 | `mkdocs.yml` |
| 主页名称、介绍和栏目入口 | `docs/index.md` |
| 课程简介和文章列表 | `docs/course/index.md` |
| 今日大学习 | `docs/journey/study/index.md` |
| 文字 | `docs/journey/notes/index.md` |
| 搬运 | `docs/journey/reposts/index.md` |
| 足迹 | `docs/journey/footprints/index.md` |
| 收藏首页 | `docs/collection/index.md` |
| 摄影栏目 | `docs/collection/photography/index.md` |
| 歌词列表 | `docs/collection/lyrics/index.md` |
| God Knows 歌词与假名注音 | `docs/collection/lyrics/god-knows.md` |
| 文女士 | `docs/collection/ms-wen/index.md` |
| Y&M | `docs/collection/y-and-m/index.md` |
| 藏品列表 | `docs/collection/treasures/index.md` |
| Asuka&Rei、Decade | `docs/collection/treasures/item-01.md`、`docs/collection/treasures/item-02.md` |
| 友情链接 | `docs/friends/index.md` |
| 自我介绍 | `docs/about/index.md` |
| 字号、颜色和页面布局 | `docs/stylesheets/extra.css` |

网站名称和主页显示名称现在都是 `srx`，可以分别在 `mkdocs.yml` 和 `docs/index.md` 中修改。页脚显示 `Copyright © 2026 ovinophobia` 和 Material for MkDocs 的主题署名。

## 评论与留言板

文章末尾已接入 Giscus 评论，顶部“留言板”用于集中交流。评论保存在 GitHub 仓库的 Discussions 中，访客登录 GitHub 并授权后即可留言；需要管理评论时打开仓库的 Discussions 页面。

课程、一路走来和收藏下的具体文章默认显示评论，栏目列表默认不显示。新建文章无需复制评论代码。若要关闭某一页的评论，在文件开头填写：

```yaml
---
comments: false
---
```

如果文件开头已经有 `---` 包围的设置，请把 `comments: false` 加到原有设置中。要给其他页面开启评论则使用 `comments: true`。

统一配置位于 `mkdocs.yml` 的 `extra.giscus`，展示模板位于 `overrides/partials/comments.html`。评论按网页路径区分，重命名或移动已发布文章前请注意保留原评论的关联。

## 填写课程模板

“课程”已分为“专业课程”“通识课程”“其他”三个栏目，课程与文章的文件位置如下。

| 课程 | 文件 |
| --- | --- |
| 生物医学信号处理 | `docs/course/major/biomedical-signal-processing.md` |
| 生物医学成像技术 | `docs/course/major/biomedical-imaging.md` |
| 嵌入式系统 | `docs/course/major/embedded-systems.md` |
| 高级程序设计 | `docs/course/major/advanced-programming.md` |
| 生物医学传感与检测 | `docs/course/major/biomedical-sensing-and-detection.md` |
| 生物医学图像处理 | `docs/course/major/biomedical-image-processing.md` |
| 仪器系统设计 | `docs/course/major/instrument-system-design.md` |
| 硬件描述语言 | `docs/course/major/hardware-description-language.md` |
| 电子系统设计与实践 | `docs/course/major/electronic-system-design-and-practice.md` |
| 模式识别与机器学习基础 | `docs/course/major/pattern-recognition-and-machine-learning.md` |
| 生产实习 | `docs/course/major/production-internship.md` |
| 生物医学光学成像前沿导论 | `docs/course/major/biomedical-optical-imaging-frontiers.md` |
| 毛概 | `docs/course/general/mao-gai.md` |
| 习概 | `docs/course/general/xi-gai.md` |
| 关于学校的日语通识课程 | `docs/course/other/university-japanese-courses.md` |
| 生仪学院暑期NUS交流 | `docs/course/other/nus-summer-exchange.md` |

用文本编辑器打开对应文件，把“待填写”“待补充”替换成自己的内容。开头依次是任课教师、学分、课程类别、成绩、学期，随后填写课程总结、建议与教师评价，末尾整理相关资料。

“关于学校的日语通识课程”和“生仪学院暑期NUS交流”使用基础文章模板，直接填写正文即可。

已有课程只需要修改正文；保存后可双击 `start-preview.cmd` 预览，再双击 `upload.cmd` 提交并上传。

## 新增课程文章

所有新文章末尾都应使用统一的返回区域：上方有细分隔线，链接下方留有空白。可以复制 `templates/article.md` 到对应栏目文件夹中再填写正文。

```markdown
[返回所属栏目](index.md)
{ .article-backlink }
```

属性行 `{ .article-backlink }` 必须紧接链接行，不要在两行之间加空行。链接路径按文章位置填写；分隔线和底部空白由样式自动生成，不必再加 `---`。这条规则也已记录在项目根目录的 `AGENTS.md`，以后生成文章时遵循。

1. 根据分类打开 `docs/course/major`、`docs/course/general` 或 `docs/course/other` 文件夹。
2. 选中一篇课程文件，按 `Ctrl+C`，再按 `Ctrl+V` 复制一份；“其他”分类也可以复制任意已有课程文件后修改。
3. 选中副本，按 `F2`，改名为 `lesson-01.md`，保留 `.md` 后缀。
4. 用文本编辑器打开新文件，修改标题和内容，按 `Ctrl+S` 保存。
5. 打开同一分类文件夹里的 `index.md`，在列表下面增加一行：

   ```markdown
   - [我的第一课](lesson-01.md) — 这一课的简单介绍。
   ```

6. 保存后，在浏览器点击“课程”并选择分类，即可通过列表进入新文章。如果还要把新文章放进左侧导航，需在 `mkdocs.yml` 的对应分类中增加一项；上传脚本会把该配置与文章一起提交。

Markdown 常用写法：`# 大标题`、`## 小标题`、`**加粗**`、`- 列表项目`、`[链接名称](网址)`。标题的井号和文字之间要留一个空格。

## 栏目页的卡片列表

栏目首页使用卡片展示文章，仍可直接用 Markdown 编辑。在对应 `index.md` 已有的 `<div class="section-card-grid" markdown="1">` 和 `</div>` 之间添加列表项即可，例如：

```markdown
- [新文章标题](new-article.md)

    在这里写一两句文章简介。
```

简介前保留四个空格，段落之间空一行。卡片仅保留标题与简介，不添加末尾的“浏览”“阅读”等提示行；歌词卡片用作品名或歌手名作为简介。保留容器标签，文末的返回链接放在 `</div>` 之后。只添加真实存在的文章链接；暂时没有文章的栏目保持留白提示。

## 在“一路走来”中写文章

“搬运”栏目已转写八篇 Word 原稿，文章位于 `docs/journey/reposts/`，配图按文章分别存放在 `docs/imgs/journey/` 下对应的文件夹，原稿中的署名和来源链接已保留。“关于这个板块”为 `docs/journey/reposts/untitled.md`，排在第一位；《京吹政治学：北宇治群像的特别之处》为 `docs/journey/reposts/hibikilogy-kitauji.md`，排在第二位。修改文章标题后请同步修改搬运列表中的卡片标题和 `mkdocs.yml` 中的导航名称。

导航中的“一路走来”包含“今日大学习”“文字”“足迹”“搬运”四个子栏目。

1. 根据内容打开 `docs/journey/study`（今日大学习）、`docs/journey/notes`（文字）、`docs/journey/footprints`（足迹）或 `docs/journey/reposts`（搬运）。
2. 在对应文件夹中创建一篇 `.md` 文章，例如 `first-note.md`。可以复制一篇已有记录，再修改标题和正文。
3. 打开同一文件夹里的 `index.md`，把等待第一篇内容的占位文字换成文章链接，例如 `- [我的第一篇记录](first-note.md)`。
4. 保存后查看本地预览。提交并推送到 GitHub 后，线上网站会自动更新。

## 收藏栏目与目录

收藏栏目统一使用 `docs/collection/`，下设 `photography`（摄影）、`lyrics`（歌词）、`ms-wen`（文女士）、`y-and-m`（Y&M）、`treasures`（藏品）。照片放在 `docs/imgs/collection/`，现有照片的内容和画质保持原样。

原艺术文章的旧网址在构建时由 `hooks/legacy_urls.py` 生成跳转；文章开头的 `comment_path` 用于关联已有评论，请保留。新文章不需要填写这个字段。

## 如果以后需要重新安装环境

在网站文件夹顶部的地址栏输入 `powershell` 并按回车，依次输入下面三行，每行输入后按回车：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m mkdocs serve
```

如果提示端口 8000 被占用，可以先关闭之前的预览窗口，或者运行：

```powershell
.\.venv\Scripts\python.exe -m mkdocs serve --dev-addr 127.0.0.1:8001
```

这时浏览器改为打开 `http://127.0.0.1:8001/`。

## 发布到 GitHub Pages

### 双击上传网站内容

1. 写好文章或调整样式，保存文件。
2. 回到项目最外层目录 `D:\MY-website`，双击 `upload.cmd`（隐藏扩展名时显示为 `upload`）。
3. 脚本先检查网站能否正常构建。通过后，输入 `1` 并回车，使用提交说明 `daily update`；也可以直接回车。
4. 如果希望自己写说明，输入 `2` 并回车，再输入说明并回车。
5. 等窗口显示“代码已与 GitHub 同步”，按任意键关闭窗口。打开仓库的 **Actions**，等最新 **Publish MkDocs to GitHub Pages** 显示绿色对勾，再访问网站。

脚本会一起提交文章、图片、样式、`mkdocs.yml` 导航配置、`overrides` 主题模板、`hooks` 跳转文件，以及模板、项目说明和发布脚本，再执行 `git push`。本地 Python 环境、生成的网站和日志不会上传。`scripts/upload.ps1` 是启动文件依赖的实现，请一起保留。

上传范围明确限定为：`docs`、`overrides`、`hooks`、`templates`、`.github/workflows`、`mkdocs.yml`、`requirements.txt`、`scripts`、`upload.cmd`、`start-preview.cmd`、`.gitignore`、`README.md`、`AGENTS.md`、`STYLE_GUIDE.md`。不在这个范围的其他本地文件不会自动加入提交。

如果没有新的内容改动，脚本会跳过创建提交，继续推送已有的本地提交。出错时窗口会保留错误提示，便于查看原因。

### 代码已推送，网站却没有更新

`Everything up-to-date` 仅表示代码已经同步，不表示网站发布成功，也不会重新触发之前失败的工作流。请打开仓库 **Actions**，查看最新发布任务是否出现红叉。

删除文章时，需要同时删除 `mkdocs.yml` 中对应的导航，以及其他文章里指向它的链接。脚本会在提交前运行 `mkdocs build --strict`，遇到构建错误就停止。

更改文件夹名称或导航时，必须把文章、配置、主题模板及辅助文件一起上传。只执行 `git add docs` 会漏掉配置，可能导致本地预览正常而 GitHub 发布失败；日常使用更新后的 `upload.cmd` 即可一起处理。

如果只是网络等临时问题，可以打开失败的工作流，点击 **Re-run all jobs** 重新运行。若是文件或配置错误，应先修复、提交并推送；新的提交会触发一次新的发布。

### 发布配置

GitHub 仓库：https://github.com/ovinophobia/ovinophobia.github.io

发布成功后的网站地址：https://ovinophobia.github.io/

`.github/workflows/ci.yml` 会在每次推送到 `main` 分支时自动安装依赖、检查构建，再把生成的网站发布到 `gh-pages` 分支。也可以在 GitHub 仓库的 Actions 页面手动运行工作流。

首次推送后，按以下步骤配置：

1. 打开 GitHub 仓库，点击顶部的 **Actions**。
2. 打开 **Publish MkDocs to GitHub Pages** 工作流，等本次运行显示绿色对勾。此时会创建 `gh-pages` 分支。
3. 点击仓库顶部的 **Settings**，再点击左侧的 **Pages**。
4. 在 **Build and deployment** 中，把 **Source** 设为 **Deploy from a branch**。
5. 在 **Branch** 下面选择 **gh-pages**，目录选择 **/ (root)**，点击 **Save**。
6. 等 GitHub Pages 部署完成。通常需要几分钟；GitHub 官方说明，推送后的更改最多可能需要 10 分钟发布。
7. 在 **Settings → Pages** 页面点击 GitHub 显示的网站链接。普通项目仓库通常使用 `https://用户名.github.io/仓库名/`；如果仓库名就是 `用户名.github.io`，地址则是 `https://用户名.github.io/`。

这里的 Source 应选 **Deploy from a branch**。工作流负责生成 `gh-pages` 分支，再由 GitHub Pages 从该分支发布。

以后修改网站后，提交并推送到 `main`，就会自动更新线上网站，无需重复设置 Pages。
