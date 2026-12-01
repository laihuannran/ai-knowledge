# Agent 出错时，怎样用 Trace 找到卡住的那一步？

> 一份草稿没交出来。沿同一条 Trace 看子 Agent 查资料、模型写稿和发起审核，找出哪一步最先失败。

专题：评测运行 · 整理于 2026-12-01

## 先说这篇在讲什么

一份草稿没交出来。沿同一条 Trace 看子 Agent 查资料、模型写稿和发起审核，找出哪一步最先失败。

## 先看一个具体例子

比较两次输出，失败那次先从最内层的 mcp.read 找原因。

## 遇到陌生概念，可以先读

<details><summary>展开前置阅读建议</summary>

- [草稿引错文章，沿执行记录去哪查？](agent-trace-debug.md)

</details>

## 先用一个类比理解

比较两次输出，失败那次先从最内层的 mcp.read 找原因。

类比只帮助建立直觉，不等同于完整机制。

## 一图看懂

![一份草稿没交出来。沿同一条 Trace 看子 Agent 查资料、模型写稿和发起审核，找出哪一步最先失败。](../dist/diagrams/lab-agent-trace.svg)

## 一条 Trace 里有多个步骤

Trace ID 把同一次运行的记录串起来。Span ID 标出一个步骤，Parent Span ID 指向上一级。例如 mcp.read 的父级是 source-review。任务 ID 用来找到业务对象，一次重试可以产生新的 Trace。

## 跑一次正常和一次失败

下载 trace_lab.py，先运行 python3 trace_lab.py，再运行 python3 trace_lab.py --fail。正常路径输出五条记录。失败路径里资料工具超时，子 Agent 和根步骤标为错误，没有走到写稿和审批。脚本模拟业务工具和 token 数，计时来自本机。

## 从单进程走到多服务

真实接入时用 OpenTelemetry SDK 建立 span，通过 W3C Trace Context 传递上下文。子 Agent 和工具服务继续建立子 span。人工审核若隔了几小时，可以用任务 ID 关联并按追踪设计链接两次运行。模型名称、输入输出 token 和工具结果按所用 GenAI 约定版本映射。

## 采集什么由排障目标决定

查慢用时长，查失败用状态和错误类型，查成本用提供商返回的用量。并行步骤的耗时可能重叠，直接相加会高估用户等待时间。正文、工具参数和凭据按数据政策最小化采集。脚本输出教学 JSON，生产接入另用 SDK 和采集器。

## 读完先记住这一句

任务跨重试或人工审批恢复时，可以用任务 ID 关联多次独立运行。

## 常见误区

核对示例所用的环境与数据，再判断结果能否用于你的场景。

## 想一想

为什么同一任务会有多个 Trace ID？

<details><summary>查看解释</summary>

任务跨重试或人工审批恢复时，可以用任务 ID 关联多次独立运行。

</details>

## 关联阅读

- [草稿引错文章，沿执行记录去哪查？](agent-trace-debug.md)

## 原始资料

- [下载 Trace 实验](https://laihuannran.github.io/ai-knowledge/assets/labs/trace_lab.py)
- [OpenTelemetry GenAI 约定入口](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
- [OpenTelemetry 工程案例](https://opentelemetry.io/blog/2026/agent-harness-genai-instrumentation/)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
