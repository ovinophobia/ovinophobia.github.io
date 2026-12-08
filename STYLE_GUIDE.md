# 网站样式规范

本文件记录已经确定的板块样式。每次新建栏目、列表页或文章前先查这里，再参考对应页面。用户有新要求时，以新要求为准，并同步更新本文件。整理规范本身不改变网站的显示效果。

## 1. 先判断页面层级

| 页面类型 | 左侧导航 | 布局与留白 | 参考文件 |
| --- | --- | --- | --- |
| 主页 | 隐藏 | 独立的头像、个人介绍与栏目入口布局 | `docs/index.md` |
| 一级栏目入口：课程、一路走来、收藏、友链、留言板、关于 | 隐藏 | 正文收窄，左右留白较多；标题和上方英文标识向右错开 | 对应栏目 `index.md` |
| 二级分类列表：专业课程、今日大学习、摄影、藏品等 | 保留 | 桌面端减少外侧留白，给正文留足宽度 | 下方板块对照表 |
| 具体文章 | 保留 | 沿用文章布局，不增加一级入口的大留白 | `templates/article.md` |

一级入口在 front matter 中设置：

```yaml
---
hide:
  - navigation
  - toc
---
```

二级列表通常只隐藏右侧目录，不能添加 `navigation`：

```yaml
---
hide:
  - toc
---
```

具体文章按需要保留右侧目录。歌词文章目前隐藏右侧目录；普通文章不强制隐藏。

桌面端顶部保持站点标识在左、一级栏目在右的一行布局，无搜索框、无第二排 tabs。窄屏按现有样式换行或横向滚动，左侧导航通过菜单按钮展开。不要重新启用 Material 的搜索框或第二排导航。

## 2. 各板块的卡片样式

下表中的类名是卡片容器的完整 `class` 值。不能只看某个页面有几张卡片来决定样式。

| 板块 / 页面 | 文件 | 容器 class 或当前状态 |
| --- | --- | --- |
| 课程首页 | `docs/course/index.md` | `section-card-grid section-card-grid--categories section-card-grid--compact` |
| 专业课程 | `docs/course/major/index.md` | `section-card-grid section-card-grid--compact` |
| 通识课程 | `docs/course/general/index.md` | `section-card-grid section-card-grid--compact` |
| 其他课程文章 | `docs/course/other/index.md` | `section-card-grid section-card-grid--compact` |
| 一路走来首页 | `docs/journey/index.md` | `section-card-grid section-card-grid--categories` |
| 今日大学习 / 月份列表 | `docs/journey/study/index.md` | `section-card-grid section-card-grid--compact` |
| 文字 | `docs/journey/notes/index.md` | `section-card-grid`，普通高度 |
| 足迹 | `docs/journey/footprints/index.md` | 暂无文章，使用 `section-empty`；有文章后默认普通卡片 |
| 搬运 | `docs/journey/reposts/index.md` | `section-card-grid`，普通高度 |
| 收藏首页 | `docs/collection/index.md` | `section-card-grid section-card-grid--categories` |
| 摄影 | `docs/collection/photography/index.md` | `section-card-grid`，普通高度 |
| 歌词 | `docs/collection/lyrics/index.md` | `section-card-grid section-card-grid--lyrics` |
| 文女士 | `docs/collection/ms-wen/index.md` | 直接展示相册，使用 `.photography-image` 居中，不使用卡片或空白提示区 |
| Y&M | `docs/collection/y-and-m/index.md` | 暂无文章，使用 `section-empty`；有文章后默认普通卡片 |
| 藏品 | `docs/collection/treasures/index.md` | `section-card-grid`，与摄影一致的普通高度，不能使用 compact |
| 友链 | `docs/friends/index.md` | `section-card-grid section-card-grid--friends` |
| 关于、留言板 | `docs/about/index.md`、`docs/guestbook/index.md` | 普通正文，无需强行添加卡片 |

“普通卡片”指仅使用 `section-card-grid`。新建收藏子栏目没有特别要求时沿用普通卡片，不能复制课程的矮卡片。无文章时使用空白提示区，不创建指向不存在文章的占位链接。

### 文字分类索引

“文字”的“随笔”“影视”是同一文章列表的筛选辅助，不是新的子栏目，不新建分类文件夹或分类页面。文章继续保留在 `docs/journey/notes/`，保留现有网址及评论关联，列表继续使用普通 `section-card-grid` 高度和列数。

- `docs/journey/notes/index.md` 提供“全部／随笔／影视”筛选；`#essays` 对应随笔，`#screen` 对应影视，默认显示全部。选择分类后只显示对应卡片，浏览器前进、后退也会恢复分类；关闭 JavaScript 时仍展示全部文章。
- 分类名称和标识集中在 `mkdocs.yml` 的 `extra.writing_categories`。`hooks/writing_categories.py` 在“文字”侧边栏文章前插入分类快捷链接，链接回文字首页并选择分类，不引入新的导航层级。侧栏用“分类索引”标识横排小标签，下方用细线和“文章列表”标识竖排文章链接，不能把分类显示为与文章相同的普通竖排链接；样式由 `navigation.css` 负责。首页仍沿用原有筛选控件。
- 新建文字文章时，使用普通文章模板，在 front matter 添加 `category: essays`（随笔）或 `category: screen`（影视），并在 `mkdocs.yml` 的“文字”分组登记文章。
- 首页新增卡片时，在标题链接后附加 `{ data-writing-category="essays" }` 或 `{ data-writing-category="screen" }`，与文章分类一致。卡片容器保留 `data-writing-list`，筛选控件保留 `data-writing-filter`。
- “文字”首页的 `data-writing-list` 是所有分类的外层容器；每个分类用 `section.writing-group` 包裹，设置 `data-writing-group="essays"` 或 `"screen"`，内部先写三级标题“随笔”或“影视”，再放普通 `section-card-grid`。每组上方由 CSS 提供细横线，将不同分类分开；新增文章加入对应组，不混排。筛选时同时隐藏不匹配的卡片及整个空分组，避免留下无文章的标题和分隔线。不要在组间重复添加 `---` 或 `<hr>`。
- 随笔末尾可使用 `[返回文字列表](index.md#essays)`，影视使用 `index.md#screen`，下一行均保留 `{ .article-backlink }`。现有返回文字首页的链接也可保留。
- 修改分类名称或标识时，同步更新配置、首页筛选、卡片属性及文章分类。不要把筛选标签做成分类卡片，不改变普通卡片高度。

### 卡片高度与列数

以下高度是卡片顶部纹理区域的高度，不是整张卡片的固定高度。整张卡片会随标题、简介和换行变化，不强制裁切标题或固定总高度。

| 样式 | 顶部纹理高度 | 屏幕宽度 641～1599px | 屏幕宽度 ≥1600px | 屏幕宽度 ≤640px |
| --- | --- | --- | --- | --- |
| 普通卡片 | 76px | 每行 2 张 | 每行 3 张 | 每行 1 张 |
| 分类卡片 `--categories` | 100px | 每行 2 张 | 每行 3 张 | 每行 1 张 |
| 紧凑卡片 `--compact` | 28px | 每行 2 张 | 每行 2 张 | 每行 1 张 |
| 歌词卡片 `--lyrics` | 90px，唱片纹理 | 每行 2 张 | 每行 3 张 | 每行 1 张 |
| 友链卡片 `--friends` | 58px | 每行 2 张 | 每行 2 张 | 每行 1 张 |

课程首页虽然同时包含 `--categories` 和 `--compact`，最终以 compact 的 28px 纹理高度及紧凑间距为准。

普通卡片纹理下方间距为 `1rem`、底部内边距为 `1.1rem`；紧凑卡片分别为 `0.6rem`、`0.65rem`。修改某个板块时优先调整该板块的容器，不直接修改全站普通卡片。

`section-card-grid--single` 是遗留单列样式，目前没有页面使用。不要因为只有一篇文章就添加它，也不要把月份列表改回单列。

### 卡片文字和写法

- 只保留标题和一段简介，不加卡片底部的“浏览”“阅读”“课程分享”等第三行。
- 歌词卡片的简介使用作品名或歌手名，不写统一的“日语歌词与假名注音……”介绍。
- 专业课程卡片的简介使用对应课程的英文名称。
- 保留整张卡片可点击的现有行为，不额外嵌套按钮、多个链接或图片封面；需要封面时按用户要求另行设计。
- 简介必须是独立段落，前面缩进四个空格，不能写成与标题同一行的“标题 — 简介”。

普通卡片写法如下。`markdown="1"`、空行和缩进均须保留：

```markdown
<div class="section-card-grid" markdown="1">

- [文章标题](article.md)

    一句话简介。

</div>
```

课程和月份列表将容器替换为 `class="section-card-grid section-card-grid--compact"`。歌词、友链、一级分类入口按上表选择，不混用修饰类。

空栏目使用 `section-empty`，提示区最小高度为 240px。有真实文章后替换成对应卡片容器。

## 3. 文章正文与特殊内容

### 通用正文

- 复制 `templates/article.md` 新建普通文章，保留标题、正文和末尾返回区域。
- 全局正文基准字号 16px、行高 1.8；普通一级标题 32px，二级标题 26px。栏目标题和首页有独立覆盖，以现有样式为准。
- 主背景为深灰绿色 `#20221f`，正文为米白色 `#e6e1d7`，强调色为金色 `#d5b27c`，卡片背景为 `#272a24`。
- 不在每篇文章中重复添加全局字体、背景、宽度或导航样式；局部排版需求单独处理。
- 普通课程分享沿用“任课教师、学分、课程类别、成绩、学期 → 课程总结与建议及教师评价 → 相关资料”的结构。其他分类的普通文章不强制套用课程分享结构。
- 空白文章只保留必要的 front matter、标题和返回链接，不替用户编写正文。

### 文章日期（文字、足迹、搬运）

`journey/notes/`（文字）、`journey/footprints/`（足迹）、`journey/reposts/`（搬运）下所有非 `index.md` 文章必须有日期行，空白文章、说明文章和草稿也保留；栏目列表不加日期，其他板块不自动套用。采用左侧短竖线，位置在一级标题和正文之间；只显示 `YYYY.MM.DD`，不加“写于”字样或图标。日期字号 14px，颜色为淡金灰 `#b9b0a0`，短线为 45% 不透明度的金色；标题下方间距 12px，日期距正文 0.9rem。样式统一由 `extra.css` 的 `.article-date` 提供。

```html
<p class="article-date">日期待填写</p>
```

填写时只需把“日期待填写”替换为真实的 `YYYY.MM.DD`；已知日期也可用 `<time datetime="YYYY-MM-DD">YYYY.MM.DD</time>`。文字、足迹的具体日期由用户填写，不根据正文链接代填。搬运文章优先使用正文原文链接显示的原始发布日期，核对后填写；不要将原文提到的其他参考网站日期当作本文日期。没有原文链接、未发布草稿、页面被验证拦截或日期不明确时，保留“日期待填写”，向用户说明原因，不猜测日期。

新文章使用 `templates/article-dated.md`，保留日期行和末尾返回区域；文字文章还须设置筛选分类。足迹目前只有栏目入口，没有具体文章，因此不为入口加日期，以后新建足迹文章按本规则执行。原先的 `2026.12.08` 预览示例已移除，不使用示例日期、素材提取日期、文件修改时间或 Git 提交日期代替真实日期。

本次核对：搬运中 7 个微信公众号原文链接均返回环境异常验证页，暂无法核实日期；《关于这个板块》没有原文链接，《京吹政治学》为未发表草稿，这 9 篇先保留待填写位置。

### 摄影、藏品与文女士相册

摄影、藏品正文和文女士相册的照片统一使用 `.photography-image`，水平居中、保持原始比例，不裁切；宽度不超过正文，最大高度为 `85svh`。示例路径按实际文章位置调整：

```markdown
![照片说明](../../imgs/collection/photo1/1.jpg){ .photography-image loading="lazy" decoding="async" }
```

首张照片可使用 `loading="eager"`，其余沿用 `lazy`。注意 `.JPG` 与 `.jpg` 的大小写；仅修改显示样式不会压缩原文件。未经用户要求，不压缩或覆盖原图。

文字和搬运文章从原稿提取的图片按文章分别存放在 `docs/imgs/journey/<文章文件名>/`，在原文相应位置引用；正文配图沿用 `.photography-image`，小尺寸表情保留原尺寸，动图必须保留动画，不把 Word 兼容表示重复当作图片插入。搬运文章保留原稿署名和原文链接，转写时不擅自改写正文。新增空白文章仅保留标题、评论设置和返回链接。

已确认的图片压缩方案：仅处理“收藏”以外已经列出的 14 个大文件。照片型 PNG 转为 JPG，现有大 JPEG 适度重编码；两张大 GIF 改为动态 WebP，保持尺寸、全部帧、每帧时长及循环设置。透明文字条、小表情、头像、课程小图和收藏图片保持原样。静态 JPG 使用质量 90、4:4:4 采样，动态 WebP 使用质量 88，均不缩小像素尺寸。原图备份位于被 Git 忽略的 `source/image-optimization-2026-12-03/originals/`，仅在本地保留、不上传；对比页、测试图片和重复压缩输出已在检查完成后清理。不将本次参数自动套用到其他图片。

藏品照片按对应文件夹放入文章：`treasure1` 对应 `item-01.md`（Asuka&Rei），`treasure2` 对应 `item-02.md`（Decade）。按照片文件名顺序插入，数字文件名按数值排序。文章改标题时同步修改 `mkdocs.yml` 与所属列表的显示名称，保留文章路径和原有评论关联。

`docs/imgs/collection/wen/` 的图片直接放入 `docs/collection/ms-wen/index.md` 相册，按文件名编号的数值顺序展示，保留实际扩展名大小写。页面保留左侧导航和末尾返回收藏首页的链接。

### 歌词与假名

歌词正文放在 `lyrics` 容器中，假名使用 ruby，保留现有分行和段落：

```html
<div class="lyrics">
  <p><ruby>心<rt>こころ</rt></ruby><br>下一行歌词</p>
</div>
```

歌词行高 2.6，段落下间距 `1.8em`，注音字号为正文的 `0.55em`。样式仅影响歌词容器，不套用到其他文章。

## 4. 返回区域与评论

文章末尾必须有返回所属列表的链接。列表页已有返回上级链接时也使用同一格式：

```markdown
[返回所属栏目列表](index.md)
{ .article-backlink }
```

属性行必须紧接链接行。上方细线、`2rem` 顶部外边距、`1.25rem` 顶部内边距和 `4rem` 底部空白由 `.article-backlink` 提供；不要额外叠加 `---` 或 `<hr>`。子栏目返回上级通常使用 `../index.md`。主页及没有返回链接的一级入口不强制加返回区域。

Giscus 由统一模板渲染：课程、一路走来、收藏下的非 `index.md` 文章默认开启，列表默认关闭；留言板显式开启。使用 front matter 的 `comments: false` 可关闭某页，不在正文重复粘贴脚本。

收藏统一使用 `docs/collection/`，原有照片位于 `docs/imgs/collection/`。原艺术文章中的 `comment_path` 和 `hooks/legacy_urls.py` 用于兼容旧评论及旧网址，请保留。新文章不要复制旧文章的 `comment_path`，否则可能串到别篇文章的评论。

## 5. 样式由哪些文件负责

### 通用链接规则

所有外部网站链接在新标签页打开，构建时由 `hooks/external_links.py` 自动添加 `target="_blank"` 和 `rel="noopener noreferrer"`，保留已有的其他 rel 属性。这条规则覆盖正文引用、原文来源、友链以及主题模板中的外链，未来新建的文章自动适用；Markdown 和 HTML 链接都不必重复手工添加属性。

外链按 `mkdocs.yml` 中 `site_url` 的域名判断。站内绝对地址、相对地址、导航卡片、返回链接和页内定位保持原有行为。邮件、电话等非网页协议不套用网页新标签页规则。

| 文件 | 负责内容 |
| --- | --- |
| `docs/stylesheets/extra.css` | 全站配色、正文字体、滚动条预留、返回区域 |
| `docs/stylesheets/navigation.css` | 顶部导航、侧栏页面留白、入口标题错位和移动端布局 |
| `docs/stylesheets/home.css` | 首页头像、个人介绍和栏目入口；不用于普通文章 |
| `docs/stylesheets/sections.css` | 栏目标题、普通/紧凑/歌词/友链卡片、列数和空白提示区 |
| `docs/stylesheets/photography.css` | 摄影照片居中与尺寸限制 |
| `docs/stylesheets/lyrics.css` | 歌词行距和假名注音 |
| `docs/stylesheets/comments.css` | 评论区域的文字和留白 |
| `overrides/main.html` | 顶部导航的统一结构 |
| `overrides/partials/comments.html` | 评论是否显示、Giscus 参数与旧评论关联 |
| `hooks/external_links.py` | 全站外部网站链接在新标签页打开 |
| `hooks/writing_categories.py` | 文字侧边栏分类快捷入口，不新增页面层级 |
| `docs/javascripts/writing-filter.js` | 文字首页分类筛选及浏览器前进、后退状态 |
| `mkdocs.yml` | 导航层级、主题、样式加载顺序和评论配置 |

## 6. 每次新建时的操作顺序

1. 查本文件的板块对照表，确认新建的是一级入口、二级列表还是文章；打开指定参考页。
2. 普通列表复制 `templates/list-standard.md`；课程或今日大学习列表复制 `templates/list-compact.md`；无文章列表复制 `templates/list-empty.md`；文字、足迹、搬运文章复制 `templates/article-dated.md`，其他普通文章复制 `templates/article.md`。
3. 修改标题、英文标识、简介、真实文章链接和末尾返回目标。模板中的占位路径必须替换成实际存在的文件。
4. 在所属栏目列表中添加入口，并在 `mkdocs.yml` 对应分组登记新页面，确保文章能显示左侧导航。
5. 核对没有误用 compact、没有因文章数量而添加 single、没有在二级列表或文章中隐藏 navigation。
6. 运行 `.venv/Scripts/python.exe -m mkdocs build --strict`，检查链接、图片、导航及返回区域；样式改动再检查对应页面的本地效果。
7. 用户更改某板块规则后同步修改本文件及受影响的模板。只有用户要求提交时才提交、推送。
