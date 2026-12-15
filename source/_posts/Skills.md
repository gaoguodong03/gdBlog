---
title: 有了 MCP，为什么Claude 还要推出 Skills？
date: 2026-01-12
tags:
  - 科普
  - MCP
  - skill
categories: 果冻的科普专区
cover: ./img/logoLLM.png
---
<iframe src="//player.bilibili.com/player.html?isOutside=true&aid=115772185649069&bvid=BV1GYBVBQEPm&cid=34940912199&p=1" scrolling="no" border="0" frameborder="no" framespacing="0" allowfullscreen="true"></iframe>
## Skills 是什么？

要想知道区别，先要知道是什么。

根据官方介绍，Claude 的 Skills 是一种模块化的能力包，它以文件夹的形式组织，

每个 Skill 包含：

- **一个** [`**SKILL.md**`](https://link.juejin.cn?target=http%3A%2F%2Fskill.md%2F "http://skill.md/") **文件**——描述该技能的详细用途和操作流程
    
- **脚本与模板**——自动化执行复杂任务，比如处理 Excel、生成 PowerPoint，或遵循品牌规范等。
    
- **资源文件**——辅助技能运行的必要材料（如代码片段、流程文档等）。
    

![[ObsidianPicture/Pasted image 20260112094242.png]]
Claude 只会在需要时，动态加载对应的 Skills。

类似于给 AI 助手装上专业“技能包”，以便完成一些特定的复杂工作。

## Skills 与 MCP 的区别

### 用人类可以理解的话来说：

- **Skills 主要聚焦于工具处理。** 例如处理文件、设计、写文章。
    
- **MCP 主要起到连接作用。** 适合深度集成外部系统，自定义上传、下载、推送等流程。[[MCP(Model Context Protocol模型上下文协议)]]
    

Skills 与 MCP 并不是竞争或替代的关系，而是结合关系。

对于普通用户、日常工作，大部分时候只需要 Skills 就足够；

对于复杂的企业场景、跨平台/自动分发等任务，使用 Skills + MCP 可以实现更加稳定和高效的输出。

###  **更直观的对比**

|场景|Claude Skills|MCP|
|---|---|---|
|提取 PDF 表格并转成 Excel|安装 Skill 后一句话搞定，自动转换|需开发 Skill 或直接用默认 Skill|
|处理网盘里的20个 PDF|需手动批量上传，Skill 单个处理|可自动批量调用网盘接口拉取文件并写入指定存储|
|处理文件同步到ERP系统|手动下载、再人工上传/导入|解析后可自动推送到ERP，通过定制化流程自动化同步|
|融合自定义OCR/业务接口|Skill仅能封装有限组件|MCP可接入任意外部API，实现自定义的数据管道|

  
## 对比普通方式

拿处理 PDF 文件来举例，**直接处理**和**使用 Skills** 的步骤：

### 1. 不用 Skills （传统方式，现场组合）

1. 用户上传 PDF 文件。
    
2. 在 Claude Code 对话中发出处理请求，例如“提取 PDF 中的表格”。
    
3. Claude AI 根据提示生成处理脚本（如用 Python 调用 pdfplumber 或 PyPDF2），并自动运行。
    
4. Claude 解析结果并返回。
    

整个过程依赖 Claude 临时生成代码 → 运行 → 修正 → 再运行。

### 2. 用 Skills 技能包（自动调用已封装脚本）

1. 用户上传 PDF 文件。
    
2. Claude 自动识别任务类型（如 PDF 提取、表单排序等）。
    
3. Claude 自动加载已经封装好的 Skill（如“PDF 处理技能包”），调用预写的脚本。
    
4. 几乎瞬时返回结果，无需反复生成和调试代码。
    

任务标准化，处理流程由 Skill 固化，Claude 类似于“调用工具箱里的工具”。

