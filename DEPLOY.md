# 果冻小配方的发布流程

[博客](https://gaoguodong03.github.io/gdBlog/) · [构建与部署记录](https://github.com/gaoguodong03/gdBlog/actions/workflows/pages.yml)

推送到 `main` 会触发 GitHub Actions。构建任务使用 Node.js 24、北京时间和锁定的 npm 依赖生成 Hexo 站点。检查通过后，单独的部署任务将 `public/` 发布到 GitHub Pages。构建失败时线上保留上一次部署。

## 写文章

在 `source/_posts/` 新建 Markdown，填写 `title` 和 `date`，例如 `date: "2026-12-15"`。日期和文件名参与生成文章地址。仓库公开，隐藏文章也能在源码中看到。私人笔记和草稿请放在 Git 忽略的目录。

首次预览运行 `npm ci`，然后运行 `npm run server`，打开 <http://localhost:4000/gdBlog/>。

```bash
git add -- "source/_posts/文章标题.md"
git diff --cached --stat
git commit -m "发布文章标题"
git push
```

新封面或附件也需要加入同一次提交。干净工作区可以用 `npm run deploy` 或 `bash deploy.sh` 代替最后的 `git push`。脚本只推送已有提交。相同提交再次推送不会重复部署，可在 Actions 的 **Deploy Hexo to Pages** 页面点击 **Run workflow**，选择 `main` 重新运行。

## 维护

文章的更新时间取自最近一次修改该文件的 Git 提交。迁移时导入的文章在首次修改前沿用原网页的更新时间。

- GitHub 仓库默认分支为 `main`，Settings → Pages → Source 选择 GitHub Actions。`github-pages` 环境允许 `main` 部署。部署使用 GitHub 自动签发的令牌，无需个人密钥。
- [随手传每日检测](.github/workflows/transfer-check.yml) 独立运行，使用仓库 Secret。博客构建不读取该密码。
- 日常回退可以在 `main` 上用 `git revert <提交号>` 后推送。需要恢复迁移前的静态站时，将 Pages 来源切回 **Deploy from a branch**，选择 `master` 和 `/ (root)`。保留该分支，不向它推送源码。
