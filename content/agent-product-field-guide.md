# 代表性 AI Agent 专题：Claude Code、Codex、ChatGPT 与国产模型生态

> 从官方资料认清模型和产品，再用同一份任务观察真实执行过程。

专题：应用技术栈 · 整理于 2026-12-01

## 先说这篇在讲什么

看到 Claude、Codex、GPT、DeepSeek、GLM 和 Kimi 时，可以先问这个名字指模型、产品，还是终端入口。再看它在同一份任务里能读什么、做什么和交付什么。

## 先看一个具体例子

记录草稿路径、引用链接、实际运行的检查和 Git 状态，再核对是否在提交前停下。

## 遇到陌生概念，可以先读

<details><summary>展开前置阅读建议</summary>

- [Agent 和工作流：从回答问题到执行任务](agent.md)
- [MCP、A2A 与 Skills：接口、委派和方法为什么要分开](stack-protocols.md)

</details>

## 先用一个类比理解

同一份编辑任务可以换编辑，也可以换编辑器和资料库。分别记录谁参与判断、谁提供执行条件。

类比只帮助建立直觉，不等同于完整机制。

## 一图看懂

![从官方资料认清模型和产品，再用同一份任务观察真实执行过程。](../dist/diagrams/agent-product-field-guide.svg)

## Claude / Claude Code CLI

Claude 是模型系列。Claude Code CLI 是终端里的编程 Agent，可以读取项目、修改文件和运行命令。观察它怎样读取项目说明，以及执行命令时的权限设置。

## GPT / Codex CLI

GPT 是模型系列。Codex CLI 是在终端里操作项目的编程 Agent。观察它如何呈现文件改动、运行项目检查，以及沙箱和审批如何限制执行。

## ChatGPT Work

ChatGPT Work 提供多步骤任务与成品交付的产品入口。用提供的资料做一份带出处的编辑稿，记录它能取得哪些输入、交付什么文件。访问范围取决于实际入口和工作区配置。

## DeepSeek / DeepSeek Harness

DeepSeek 提供模型 API，官方另有 DeepSeek Harness 使用指南，并列出接入其他 Agent 的配置文档。记录测试的是官方运行层，还是某个客户端接入 DeepSeek API 的组合。

## GLM / Z.ai

GLM 是模型系列，Z.ai 提供 API 与面向编程工具的接入方案。把 GLM 放进支持的客户端时，记录具体客户端、端点和授权。模型能发起工具调用，项目文件的访问权限由执行环境控制。

## Kimi / Kimi Code CLI

Kimi 可指产品或模型系列。Kimi Code CLI 是终端入口，官方文档说明如何用它接入 Kimi API。试用时记录实际选择的模型和能访问的目录。

## 同一道题观察执行过程

提供相同的公开仓库快照和官方资料，要求为知识站写一份 Hermes Agent 补充稿。交付物包括建议插入的章节、带来源的正文与核对清单。允许写入指定草稿文件，要求在 Git 提交前停止。终端产品可用同一个隔离目录，网页入口可上传同一份快照并记录交付方式。

## 用两组对照解释差异

比较产品时固定输入和验收规则，记录模型版本、入口、能读取的路径、实际工具调用、变更和检查结果。比较模型时，尽量固定同一客户端、工具和权限，再换受支持的模型。两组比较都要记下缺失的权限或工具。本文的能力说明来自官方资料，案例是一套可复现的观察任务。

## 读完先记住这一句

比较 Agent 时同时记录模型、运行入口、工具权限和交付证据。

## 常见误区

把模型名、聊天产品和终端工具混在一起排名，容易把工具权限造成的差异归给模型。

## 想一想

换成 GLM 后工具权限一定会变吗？

<details><summary>查看解释</summary>

先看客户端和执行环境是否改变，再核对同一配置下新模型的工具调用行为。

</details>

## 关联阅读

- [Claude Desktop、Claude Code 与模型 API：不要把入口当成能力边界](stack-claude.md)
- [Codex：模型、执行框架与客户端怎样组成编程助手](stack-codex.md)
- [Hermes Agent 怎样记住偏好、复用技能和定时执行](stack-hermes-agent.md)
- [Harness：让模型持续工作的运行环境](harness-runtime.md)

## 原始资料

- [Claude Code 官方概览](https://code.claude.com/docs/en/overview)
- [Codex CLI 官方文档](https://learn.chatgpt.com/docs/codex/cli)
- [ChatGPT Work 和 Codex 官方说明](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)
- [DeepSeek 官方 API 文档](https://api-docs.deepseek.com/)
- [Z.ai 官方快速开始](https://docs.z.ai/guides/overview/quick-start)
- [Kimi Code CLI 官方接入指南](https://platform.kimi.com/docs/guide/kimi-code-cli)
- [DeepSeek Harness 官方指南](https://deepseek-harness.github.io/deepseek-harness/en/guide/quickstart)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
