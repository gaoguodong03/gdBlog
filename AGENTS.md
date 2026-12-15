# 果冻小配方 · AI 维护指南

这是 Hexo 8 + Butterfly 的中文博客，定位为**个人收藏夹与个人知识库**（主要记录 AI、VPS、Hexo 部署与工程实践，日常主要通过全站搜索回看）。[线上站点](https://gaoguodong03.github.io/gdBlog/) 部署在子路径 `/gdBlog/`。先读本文件与 [DEPLOY.md](DEPLOY.md)，再执行 `git status -sb`，确认当前分支、已暂存内容和用户已有的改动。以下路径均相对仓库根目录。

## 文件放在哪里

| 要做的事 | 维护位置 | 注意事项 |
| --- | --- | --- |
| 发表文章 | `source/_posts/文章标题.md` | 每篇一个 Markdown 文件。保留可读的中文文件名。 |
| 封面、头像、站点背景、标志 | `source/img/` | 文章封面写 `cover: ./img/logoLLM.png`，主题配置通常写 `/img/文件名`。 |
| 首页小图 | `source/img/thumbs/` | 轻量 WebP。列表封面在 `_config.butterfly.yml` 的 `cover.thumbnails` 按原文件名映射。更新原图时检查对应小图。 |
| 正文插图 | 优先使用用户的 PicGo 图床 | 采用标准 Markdown。经确认需要随站托管时，放在 `source/article-assets/<主题英文名>/`。 |
| 原图、压缩候选、预览 | `image-candidates/YYYY-MM-DD-主题英文名/`、`output/playwright/` | 仅本地保留。候选目录加 README 记录来源与用途，只把选定版本放进站点。 |
| 草稿、私有笔记 | `source/_drafts/`、`note/` | 这些目录仅在本地使用。`hidden: true` 不能保护隐私，已提交的源码会公开。 |
| 独立演示文稿 | `source/presentations/<slug>/index.html` | 同目录放依赖。文章入口参考 `scaffolds/presentation.md`。保留 `skip_render`。 |
| 页面与友链 | `source/{categories,tags,link}/index.md`、`source/_data/link.yml` | 分类、标签来自文章头部，修改名称可能影响旧网址。 |
| 随手传 | `source/transfer/` | 页面、样式、逻辑、前端公开配置分别在 `index.md`、`transfer.css`、`transfer.js`、`sync-config.json`。 |
| 全站设置 | `_config.yml` | 域名、时区、永久链接、分页、搜索、插件和渲染规则。 |
| 主题设置 | `_config.butterfly.yml` | 导航、标题、头像、背景、默认封面、侧栏、页脚及开关。先找现有配置。 |
| 自定义样式与脚本 | `source/css/`、`source/js/` | 用主题模板的 `url_for` 引入。避免在主题目录重复存放同名文件。 |
| 主题结构 | `themes/butterfly/layout/`、`themes/butterfly/source/css/` | 本仓库维护了定制版。需要改模板时改 Pug，主题样式用 Stylus。不要直接改 `node_modules/`。 |
| 依赖与发布 | `package.json`、`package-lock.json`、`.github/workflows/pages.yml` | 依赖变更同步锁文件。随手传的定时检测在 `transfer-check.yml`，密码只放 GitHub Secrets。 |

根目录使用 Git 白名单。新增需要同步的顶层文件时检查 `.gitignore`，用 `git check-ignore -v -- 路径` 排查。不要强制添加私人资料、编辑器配置、原始候选图、密钥或生成目录。不要修改 `public/`、`db.json`、`.deploy_git/` 来修复线上问题。

## 新文章示例

```yaml
---
title: "文章标题"
date: "2026-12-15"
tags:
  - AI
categories: AI
cover: ./img/logoLLM.png
---
```

- 日期换成用户指定的日期或实际发表日期，时区为北京时间。必须有 `date`（格式 `YYYY-MM-DD`，CI 会校验），旧稿的 `data`、`created`、`published` 不能代替它。旧文的日期和文件名共同决定网址，未经要求不要改动。
- **写作风格（知识库笔记风）**：默认用中文。保留用户指定的标题、原始链接和术语，行文精炼直给，优先按「核心问题 / 原理要点 / 实践或命令 / 参考链接」组织，方便日后通过全站搜索回看。
- **分类精简**：新文章优先归入 `AI` 或 `运维部署` 两个大类；不再刻意维护复杂目录树，历史文章原有分类（如「果冻的理论学习」「果冻的航海日志」「果冻的奇妙小工具」「Hello-Agents」）保持原样不改。
- **暂不配图约定**：用户未提供图床链接且未要求本地插图时，正文保持纯文字（需要结构说明时用代码块、表格或文字结构图代替），不强求配正文图；避免新增 Obsidian 专用的 `![[...]]`。
- **封面复用速查**（均位于 `source/img/`，写作时优先直接复用，新封面用 SVG/WebP 控制在 200 KB 内，核对大小写和扩展名，正文截图不要堆在封面目录）：
  - 通用大模型 / LLM：`./img/logoLLM.png`
  - Gemini / 多模态：`./img/cover-gemini.svg`（或 `./img/logoGoogle.jpg`）
  - 意图识别 / 路由分类：`./img/cover-intent.svg`
  - AI Agent / 工作流：`./img/logoAIAgent.png`、`./img/logoAgent.png`
  - 技术大会 / 峰会纪要：`./img/cover-conference.svg`
  - AI Infra / 基础设施：`./img/logoInfra.jpg`
  - VPS / 服务器与运维部署：`./img/cover-vps.svg`
  - Hexo / 博客搭建：`./img/logoHexo.jpg`
  - 其他专项：`./img/logoClaude.png`、`./img/logoSkill.png`、`./img/logoDeepsearch.jpg`、`./img/logoDify.jpg`
- 正文图（如有图床）示例为 `![说明](https://raw.githubusercontent.com/gaoguodong03/gdBlogPic/img/img/<timestamp>.png)`。本地 Markdown 图片可写 `/article-assets/<slug>/图名.svg`，Hexo 会补站点前缀。原生 HTML、iframe 和注入脚本须检查最终网址，避免漏写或重复 `/gdBlog/`。

## 首页维护

- 首页背景、头像和导航标志分别由 `_config.butterfly.yml` 的 `background`、`avatar.img`、`nav.logo` 控制。首页样式和花瓣动画在 `source/css/site.css`，花瓣结构在 `themes/butterfly/layout/includes/header/index.pug`。
- 列表使用 `themes/butterfly/layout/includes/mixins/indexPostUI.pug`，优先加载缩略图，未指定缩略图时使用原封面。新增封面应直接选轻量文件。不要为每一张小图重复生成缩略图。
- 新增动效优先使用本地 CSS，适配 `prefers-reduced-motion`。不要为了装饰全站加载未使用的插件、第三方字体或脚本。

## 验证和发布

1. 首次安装或锁文件变化后使用 Node.js 24 执行 `npm ci`。日常写文章无需启动 `npm run server` 预览，直接运行 `npm run build`（或 `npx hexo generate`），检查构建日志有无报错，并确认文章 front-matter 包含 `date: YYYY-MM-DD`、生成的 `public/` 页面与搜索索引 `public/search.xml` 正常产出。
2. 仅修改样式、布局或脚本时，如需要再启动 `npm run server` 检查 [本地首页](http://localhost:4000/gdBlog/)、控制台与移动端显示。
3. 只写作或修改时停在本地，把文章正文或改动摘要发给用户审阅。用户明确要求发布后，逐个暂存获准公开的文件，检查 `git diff --cached --stat`、`git diff --cached` 和 `git log origin/main..HEAD`。不要清理、覆盖或夹带其他人的改动。
4. **推送到 main 就会发布。** 提交后执行 `git push`。干净工作区也可用 `npm run deploy` 或 `bash deploy.sh` 推送已有提交。不要运行旧的 `hexo deploy`、强制推送或覆盖静态回退分支 `master`。
5. 核对 [Actions](https://github.com/gaoguodong03/gdBlog/actions/workflows/pages.yml) 中对应提交的构建和部署结果，再检查线上网址。向用户区分本地完成、已推送和已上线，并给出文件及验证结果。
