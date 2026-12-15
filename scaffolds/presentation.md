---
title: "{{ title }}"
date: {{ date }}
tags:
  - 组会汇报
  - PPT
categories: 果冻的航海日志
cover: ./img/logoLLM.png
---

<!--
使用说明：
1. 将收到的单个 HTML 文件保存为 source/presentations/DECK-SLUG/index.html。
2. 将每一处 DECK-SLUG 替换为实际内容。
3. 若 PPT 使用本地图片、字体或 JS，也将这些文件放在同一目录；HTML 中保留相对路径即可。
-->

这里记录本次组会汇报。下方是可交互的 HTML 版 PPT；可直接在框内翻页，也可以在新窗口中打开。

<style>
  .ppt-deck {
    width: min(100%, 1120px);
    margin: 2rem auto;
    border: 1px solid var(--style-border, rgba(60, 60, 67, 0.18));
    border-radius: 16px;
    overflow: hidden;
    background: var(--card-bg, #fff);
    box-shadow: 0 14px 34px rgba(27, 31, 35, 0.12);
  }

  .ppt-deck__bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    padding: 0.8rem 1rem;
    color: var(--font-color, #24292f);
    background: var(--card-bg, #fff);
    font-size: 0.9rem;
  }

  .ppt-deck__bar strong {
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }

  .ppt-deck__open {
    flex: 0 0 auto;
    color: var(--btn-bg, #49b1f5);
    text-decoration: none;
  }

  .ppt-deck__stage {
    position: relative;
    width: 100%;
    aspect-ratio: 16 / 9;
    background: #111827;
  }

  .ppt-deck__stage iframe {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    border: 0;
  }

  @media (max-width: 600px) {
    .ppt-deck {
      margin: 1.25rem 0;
      border-radius: 10px;
    }

    .ppt-deck__bar {
      padding: 0.65rem 0.75rem;
    }
  }
</style>

<section class="ppt-deck" aria-label="{{ title }}">
  <div class="ppt-deck__bar">
    <strong>{{ title }}</strong>
    <a class="ppt-deck__open" href="/gdBlog/presentations/DECK-SLUG/" target="_blank" rel="noopener noreferrer">新窗口打开 ↗</a>
  </div>
  <div class="ppt-deck__stage">
    <iframe
      src="/gdBlog/presentations/DECK-SLUG/"
      title="{{ title }}"
      loading="lazy"
      allowfullscreen>
    </iframe>
  </div>
</section>

## 汇报要点

可在这里补充文字摘要、论文链接、实验设置或 Q&A。PPT 本身保持独立，文章内容不会影响其脚本、动画和键盘翻页。
