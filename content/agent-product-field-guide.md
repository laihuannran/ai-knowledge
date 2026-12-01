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

以补写知识站为例，Claude Code 可以先读目录配置，再定位相关正文，根据工具返回的结果继续查找。项目约定可写入 CLAUDE.md，工具权限由权限配置管理。先让它输出编辑计划，等你检查了落点，再允许它写草稿。查看差异时，把它引用到的章节和实际打开过的文件逐项对照。

## GPT / Codex CLI

GPT 是模型系列。Codex CLI 是在终端里操作项目的编程 Agent。观察它如何呈现文件改动、运行项目检查，以及沙箱和审批如何限制执行。

Codex CLI 可以把仓库中的项目约定带进任务上下文，通过终端工具读取文件或运行检查。用只读沙箱跑第一次审阅，观察它是否实际定位到目标章节。第二次允许指定工作区写入后，再检查 diff 是否只有约定的草稿文件。工具调用、命令退出状态和文件变更可以分别核对。

## ChatGPT Work

ChatGPT Work 提供多步骤任务与成品交付的产品入口。用提供的资料做一份带出处的编辑稿，记录它能取得哪些输入、交付什么文件。访问范围取决于实际入口和工作区配置。

同样的任务可以用公开链接或上传的快照提供资料，要求 Work 交一份带链接的 Markdown 草稿。验收时先检查它引用的是你给定的快照，还是后来更新的在线页面。工作区有连接器时，实际可读范围要用这次任务的来源和执行记录核对。

## DeepSeek / DeepSeek Harness

DeepSeek 提供模型 API，官方另有 DeepSeek Harness 使用指南，并列出接入其他 Agent 的配置文档。记录测试的是官方运行层，还是某个客户端接入 DeepSeek API 的组合。

官方 Harness 的 Web 界面需要选择工作区并配置模型，然后才可发起任务。对照实验可以固定工作区和文件权限，先跑官方 Harness，再另用支持 DeepSeek 的客户端。记录两次分别用了谁的文件工具、谁负责批准命令，才能解释结果差异。

## GLM / Z.ai

GLM 是模型系列，Z.ai 提供 API 与面向编程工具的接入方案。把 GLM 放进支持的客户端时，记录具体客户端、端点和授权。模型能发起工具调用，项目文件的访问权限由执行环境控制。

固定 CLI 和工具清单，先发送同一份任务，再切到受支持的 GLM 配置复跑。观察模型能否选择适合的读文件工具，调用失败后能否依据错误修正参数。登录或端点错误应单独记录，因为这类失败发生在任务开始之前。

## Kimi / Kimi Code CLI

Kimi 可指产品或模型系列。Kimi Code CLI 是终端入口，官方文档说明如何用它接入 Kimi API。试用时记录实际选择的模型和能访问的目录。

官方指南把终端程序和模型 API 的配置分开说明。试跑时先确认 CLI 的工作目录，再记录实际模型和端点类别。用仓库文件状态确认它有没有写入文件，并检查草稿有没有引用真实存在的章节。

## 同一道题观察执行过程

提供相同的公开仓库快照和官方资料，要求为知识站写一份 Hermes Agent 补充稿。交付物包括建议插入的章节、带来源的正文与核对清单。允许写入指定草稿文件，要求在 Git 提交前停止。终端产品可用同一个隔离目录，网页入口可上传同一份快照并记录交付方式。

## 用两组对照解释差异

比较产品时固定输入和验收规则，记录模型版本、入口、能读取的路径、实际工具调用、变更和检查结果。比较模型时，尽量固定同一客户端、工具和权限，再换受支持的模型。两组比较都要记下缺失的权限或工具。本文的能力说明来自官方资料，案例是一套可复现的观察任务。

## 执行记录：Codex 桌面会话

2026-12-01，以知识站提交 1a3df84 的独立副本复跑只读任务。用 rg 检查 content/book.json，找到第 4 篇「本地聊天和自托管工具」，正文 slug 位于第 208 行。读取 content/stack-hermes-agent.md，并在第 84 行找到 Nous Research 官方仓库。git status --short 输出为空，HEAD 仍为 1a3df84。桌面会话的实际行为与终端 CLI 分开记录。

补充草稿：Hermes Agent 可以把每周行业周报拆成多个步骤。定时任务负责启动，记忆提供关注方向，Skill 约定检索和整理步骤，工具取得新资料。拿到草稿后，读者可以逐条打开出处核对日期和材料。官方仓库见文末。

## CLI 实验怎样判定成功

同一快照分别启动 Codex CLI 0.163.0 和 Claude Code 2.1.150。任务要求读取目录和 Hermes 正文、运行 git status --short、交付草稿。只有出现项目工具调用和最终产物才计为完成。客户端连接或模型服务失败应作为环境结果保留，后续试跑沿用同一份输入。ChatGPT Work、DeepSeek、GLM、Kimi 的条目为官方资料核对。

本轮观察窗口内，Codex CLI 日志显示刷新模型列表超时，Claude Code 流式日志连续报告 server_error 并重试。两次启动均未观察到项目工具调用或最终草稿，两个副本的 Git 状态为空。这组结果用于记录运行条件，无法据此比较两款产品的任务能力。

## 图解：产品对照如何保持输入一致

![逐次记录模型、入口与环境。](../dist/diagrams/agent-product-field-guide-detail-1.svg)

逐次记录模型、入口与环境。


## 图解：工具调用如何留下证据

![执行记录可以支撑对交付结果的判断。](../dist/diagrams/agent-product-field-guide-detail-2.svg)

执行记录可以支撑对交付结果的判断。


## 放在一起对比

| 观察入口 | 重点检查 | 本次证据 |
| --- | --- | --- |
| Codex 桌面 | 文件定位、来源、Git 状态 | 完成只读复跑 |
| Codex CLI / Claude Code CLI | 项目读取、命令执行、草稿 | 启动后未取得任务产物 |
| ChatGPT Work | 来源和可下载交付物 | 官方资料 |
| DeepSeek / GLM / Kimi | 端点、运行环境与工具权限 | 官方资料 |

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
- [Claude Code 执行机制](https://code.claude.com/docs/en/how-claude-code-works)
- [Claude Code 权限](https://code.claude.com/docs/en/permissions)
- [Hermes Agent 官方仓库](https://github.com/NousResearch/hermes-agent)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
