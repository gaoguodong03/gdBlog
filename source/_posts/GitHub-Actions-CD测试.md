---
title: "GitHub Actions 自动部署（CD）测试"
date: "2026-12-15"
tags:
  - Hexo
  - GitHub Actions
categories: 运维部署
cover: ./img/logoHexo.jpg
---

这是一篇用于验证博客 GitHub Actions 自动构建与部署（CD）流程的测试文章。

## 核心问题

确认向 `main` 分支推送新文章后，是否能够自动触发 `.github/workflows/pages.yml` 完成 Hexo 站点构建并发布到 GitHub Pages。

## 流程要点

- **触发条件**：推送提交到 `main` 分支（`push: branches: [main]`）。
- **构建环境**：Ubuntu + Node.js 24，时区 `Asia/Shanghai`。
- **校验项**：检查 `index.html`、`archives/index.html`、`search.xml`、`transfer/index.html` 等产物及文章 `date` front-matter 格式。
- **发布方式**：通过 `actions/deploy-pages` 自动部署到 `github-pages` 环境。
