---
title: 随手传
top_img: false
aside: false
comments: false
---

{% raw %}
<link rel="stylesheet" href="./transfer.css">
<div class="transfer">
  <p class="transfer-notice" id="transfer-notice" role="status">正在连接随手传…</p>
  <form id="transfer-login" class="transfer-composer" method="post" hidden>
    <label for="transfer-email">邮箱</label>
    <input id="transfer-email" name="email" type="email" value="2987371922@qq.mail" autocomplete="username" required>
    <label for="transfer-password">密码</label>
    <input id="transfer-password" name="password" type="password" autocomplete="current-password" aria-describedby="transfer-password-hint" required>
    <div id="transfer-password-hint" class="transfer-hint">密码提示 <code>suGD</code></div>
    <button class="transfer-save" type="submit">登录</button>
  </form>
  <section id="transfer-workspace" aria-label="随手传" hidden>
    <div class="transfer-account">
      <span id="transfer-account-email"></span>
      <button type="button" id="transfer-refresh">刷新记录</button>
      <button type="button" id="transfer-logout">退出</button>
    </div>
    <form id="transfer-form" class="transfer-composer">
      <label for="transfer-input" id="transfer-label">新内容</label>
      <textarea id="transfer-input" rows="4" maxlength="50000" placeholder="粘贴文字、链接或代码…" required></textarea>
      <div class="transfer-toolbar">
        <span id="transfer-status" role="status"></span>
        <button id="transfer-cancel" type="button" hidden>取消编辑</button>
        <button class="transfer-save" type="submit">保存</button>
      </div>
    </form>
    <form id="transfer-file-form" class="transfer-composer transfer-file-panel">
      <div class="transfer-file-header">
        <label for="transfer-file">上传文件</label>
        <span id="transfer-file-limit" class="transfer-hint">每个文件最多 40 MB</span>
      </div>
      <div class="transfer-quota">
        <span id="transfer-quota-text" role="status">正在读取文件额度…</span>
        <meter id="transfer-quota-meter" min="0" max="1000000000" value="0" aria-label="1 GB 文件额度已用" hidden></meter>
      </div>
      <div class="transfer-toolbar transfer-file-toolbar">
        <input id="transfer-file" type="file" aria-describedby="transfer-file-limit" required>
        <button class="transfer-save" type="submit">上传</button>
      </div>
      <div id="transfer-file-status" class="transfer-hint" role="status"></div>
    </form>
    <div class="transfer-list-heading">记录 <span id="transfer-count"></span></div>
    <p id="transfer-empty" hidden>还没有记录。保存文字或上传文件后会显示在这里。</p>
    <ul id="transfer-list" aria-label="随手传记录"></ul>
  </section>
  <template id="transfer-entry">
    <li class="transfer-entry">
      <div class="transfer-entry-meta">
        <span class="transfer-entry-date"></span>
        <div class="transfer-actions">
          <button type="button" data-action="edit">编辑</button>
          <button type="button" data-action="copy">复制</button>
          <button type="button" data-action="download" hidden>下载</button>
          <button type="button" data-action="delete">删除</button>
        </div>
      </div>
      <div class="transfer-entry-content"></div>
    </li>
  </template>
</div>
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.119.2/dist/umd/supabase.js" integrity="sha384-A97u3Qnt9GZHURO9YJZRe7VQgGUeFzcv6I1oIGnUTxQrCxnpQMwR0/G8F2zt9abZ" crossorigin="anonymous" defer></script>
<script src="https://cdn.jsdelivr.net/npm/tus-js-client@4.3.1/dist/tus.min.js" integrity="sha384-UlHjK3F7TCQCEUpnoa1ohMbP2oaWB3Aypv4gMo511vaZ86uUZ0Zv7UzZ0J1zRUT1" crossorigin="anonymous" defer></script>
<script src="./transfer.js" defer></script>
{% endraw %}
