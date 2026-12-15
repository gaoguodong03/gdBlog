---
title: 飞书权限
date: 2026-03-06
tags:
  - OpenClaw
  - Agent
  - LLM
categories: 果冻的奇妙小工具
cover: ./img/logoOpenClaw.png
---
## OpenClaw 接入飞书
**效果**：接入飞书后，无需打开浏览器和PowerShell界面，直接在飞书客户端（手机/电脑端）就能向Copaw发送指令，实现远程交互。

#### **阶段1：飞书开放平台创建应用，获取凭证**

1. 访问「飞书开放平台」（https://open.feishu.cn/），用飞书账号登录；
2. 点击「创建企业自建应用」，填写应用名称、描述（任意填写，便于识别），提交创建；
3. 进入应用后台，找到「凭证与基础信息」模块，复制「App ID」和「App Secret」（后续需要用到，妥善保存）。

#### **阶段2：配置机器人权限（关键，否则无法接收消息）**

1. 在应用后台左侧，找到「能力」选项，启用「机器人」功能；
2. 进入「权限管理」，点击「批量导入/导出权限」；
3. 将以下JSON代码复制到「权限导入」框中，点击导入（无需修改任何内容）：
```
{ "scopes": { "tenant": [ "aily:file:read", "aily:file:write", "application:application.app_message_stats.overview:readonly", "application:application:self_manage", "application:bot.menu:write", "cardkit:card:write", "contact:contact.base:readonly", "contact:user.employee_id:readonly", "corehr:file:download", "docs:document.content:read", "event:ip_list", "im:chat", "im:chat.access_event.bot_p2p_chat:read", "im:chat.members:bot_access", "im:message", "im:message.group_at_msg:readonly", "im:message.group_msg", "im:message.p2p_msg:readonly", "im:message:readonly", "im:message:send_as_bot", "im:resource", "sheets:spreadsheet", "wiki:wiki:readonly" ], "user": [ "aily:file:read", "aily:file:write", "contact:contact.base:readonly", "im:chat.access_event.bot_p2p_chat:read" ] }}
```
#### **阶段3：配置事件回调，订阅消息**

1. 在应用后台，找到「事件与回调」→「事件配置」；
2. 订阅方式选择「长连接」（无需配置回调地址，简化操作）；
3. 点击「添加事件」，搜索「接收消息 v2.0」，选中并订阅该事件，保存配置。
#### **阶段4：发布应用，飞书内添加机器人**

1. 进入「应用发布」→「版本管理与发布」，点击「创建版本」，填写简单的版本信息（任意填写）；
2. 保存后点击「发布」，企业自建应用审核速度极快，一般几秒即可通过；
3. 打开飞书客户端，进入「工作台」，点击「添加常用」，搜索你创建的机器人名称；
4. 添加完成后，双击机器人图标，即可进入对话界面，发送消息测试。
#### **阶段5：Copaw绑定飞书凭证**

回到Copaw网页控制台，点击「频道」，找到飞书选项，填入之前复制的「App ID」和「App Secret」，保存并启用，此时飞书与Copaw已成功绑定，可正常交互。