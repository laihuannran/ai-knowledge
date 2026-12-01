# 同一份草稿任务：固定脚本和 Agent 分别怎么做？

> 用同一个公开仓库任务对照固定工作流和模型驱动的 Agent，检查它们读取和交付的证据。

专题：应用技术栈 · 整理于 2026-12-01

## 先说这篇在讲什么

给同一份知识站仓库，请它们找出 Hermes Agent 所在章节并写一段带出处的草稿。下载脚本会按预定步骤执行。另有一份 Codex 桌面的执行记录，可以对照两边实际读了哪些文件、最后交了什么。

## 先看一个具体例子

预期定位到「本地聊天和自托管工具」，并返回 Nous Research 官方仓库链接。

## 遇到陌生概念，可以先读

<details><summary>展开前置阅读建议</summary>

- [代表性 AI Agent 专题：Claude Code、Codex、ChatGPT 与国产模型生态](agent-product-field-guide.md)

</details>

## 先用一个类比理解

同一份编辑任务可以交给固定流程，也可以交给能自己决定下一步的助手。

类比只帮助建立直觉，不等同于完整机制。

## 一图看懂

![用同一个公开仓库任务对照固定工作流和模型驱动的 Agent，检查它们读取和交付的证据。](../dist/diagrams/lab-agent.svg)

## 固定题目和验收条件

以公开仓库提交 1a3df84 为共同输入，定位 Hermes Agent 在哪一章，交一段草稿、一条官方出处和当前 Git 状态。只读运行，完成后停下。

## 先跑一遍固定工作流

下载实验脚本，执行 python3 ai_labs.py agent --repo 你的仓库路径。脚本读取目录 JSON、对应 Markdown 和 Git 状态，检查官方链接是否存在，再输出草稿。它的步骤和草稿模板由代码预先决定。

## 再看模型驱动的执行记录

站内产品专题记录了 Codex 桌面怎样用 rg 找到目录位置和官方出处，并用 git status 核实工作区。Codex CLI 与 Claude Code CLI 的试跑发生服务错误，没有产出可比较的结果。

## 换一个条件观察失败

在临时副本里移走正文，再运行固定工作流。观察程序在哪里停下。给模型驱动的助手同样的输入，观察它是否说明缺文件、停下来等资料，以及是否凭空给出出处。

## 读完先记住这一句

核对它读过的文件、给出的来源和 Git 状态，确认草稿确实来自这份仓库。

## 常见误区

脚本成功可以验证流程证据，模型自主选工具需要单独观察。

## 想一想

怎样确认助手真的读过仓库？

<details><summary>查看解释</summary>

对照工具读取记录、引用出处和仓库状态，核实交付物是否来自这份快照。

</details>

## 关联阅读

- [代表性 AI Agent 专题：Claude Code、Codex、ChatGPT 与国产模型生态](agent-product-field-guide.md)

[下载 Python 实验脚本](../assets/labs/ai_labs.py)

## 原始资料

- [Hello-Agents 课程](https://github.com/datawhalechina/hello-agents)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
