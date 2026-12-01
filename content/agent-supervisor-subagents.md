# 主 Agent 怎样带两个子 Agent 查资料？

> 用同一个补稿任务学会主 Agent 分配任务、收回核对结果，再与单 Agent 基线对照。

专题：智能体 · 整理于 2026-12-01

## 先说这篇在讲什么

你要给知识站补一篇带出处的文章。可以让一个助手读完所有材料，也可以让它请两个子 Agent 各读一份，再收回来写稿。下面先看任务怎样拆，再看怎样判断这次分工值不值。

## 先看一个具体例子

一个子 Agent 找到了官方原文，另一个只找到转述。主 Agent 保留已核对的出处，并标出尚缺原文的陈述。

## 遇到陌生概念，可以先读

<details><summary>展开前置阅读建议</summary>

- [多智能体协作：分工收益与协调成本](multi-agent-coordination.md)

</details>

## 先用一个类比理解

编辑可以自己查完两份资料，也可以请两人各核对一份，最后由编辑合稿。

类比只帮助建立直觉，不等同于完整机制。

## 一图看懂

![用同一个补稿任务学会主 Agent 分配任务、收回核对结果，再与单 Agent 基线对照。](../dist/diagrams/agent-supervisor-subagents.svg)

## 先让主 Agent 查目录

给知识站补写 Hermes Agent 文章。主 Agent 先用普通查询工具检查是否已有条目。查重规则明确，工具返回链接即可。若主题已收录，返回已有文章并结束任务。

## 把两条可以独立核对的陈述分开

子 Agent 甲只核对官方仓库怎样描述定时任务。子 Agent 乙只核对官方文档怎样描述记忆。给每个子 Agent 一条待核实陈述、允许读取的来源和停止条件。两项互不依赖，可以并行。

## 约定子 Agent 怎样交回结果

每个子 Agent 返回待核实陈述、短原文、来源链接和结论。结论可以是支持、矛盾或证据不足。主 Agent 核对引用后合成草稿。发生冲突时保留两条来源，交给人工审阅。

## 三套官方实现怎样称呼它

LangChain 生态把主 Agent 统筹子 Agent 称为 Supervisor / Subagents。OpenAI Agents SDK 把这种方式叫 Manager / Agents as Tools。Claude Code 支持用独立上下文的子 Agent 承担研究等任务，再把结果带回主会话。

## Star 说明了什么

2026-12-01 查询 GitHub 仓库，LangGraph 为 45,647 Star，OpenAI Agents SDK Python 为 30,967 Star。这是仓库关注度。多套官方实现支持这一模式，可用作专题案例的选型依据。公开仓库数据未给出各协作模式的使用量。

## 子 Agent、Handoff 和 A2A 怎么选

由同一个主 Agent 对用户交付时，可以调用子 Agent。需要专家直接接管剩余对话时，可用 Handoff。审核由独立服务承担时，可以用 A2A 交任务，查询进度并取回结果。A2A 也可以用在主 Agent 统筹下。

## 用同一道题对照两种做法

固定模型、资料快照、可用工具和验收规则。基线是一个 Agent 直接查两份资料，对照组是主 Agent 并行委托两个子 Agent。两组都交草稿和引用，要覆盖资料完整、链接打不开、来源冲突三种输入。

## 什么时候值得拆分

逐条核对引用支持了几个陈述，记录总耗时、工具调用次数、模型 token 和未完成原因。若独立核对改善了引用或缩短了耗时，再权衡额外成本。两个子任务需要频繁交换中间结果时，先看单 Agent 基线。这里提供可复现方案，暂无真实模型横评数据。

## 公开工程案例：给多个 Agent 框架加上统一监控

OpenTelemetry 在 2026 年 11 月 12 日发布案例。主 Agent 管状态和步骤，研究、计划、实现与验证由不同角色承担。Weaver 用来检查实际发出的遥测字段是否符合 GenAI 约定，工程师审核计划和最终改动。我们做知识站核对时可以照着问：子 Agent 返回什么，由谁检查，检查结果怎样影响交付。案例是团队公开的实现记录。

## 读完先记住这一句

让主 Agent 负责最终交付，给子 Agent 可独立核对的题目和明确的返回要求。

## 常见误区

只看子 Agent 数量或仓库 Star 来判断方案效果。要用同样的题目和验收规则复跑。

## 想一想

什么时候让专家直接接管对话？

<details><summary>查看解释</summary>

需要专家直接向用户完成剩余对话时考虑 Handoff。需要统一合稿时，主 Agent 可以收回子任务结果。

</details>

## 关联阅读

- [A2A 任务：消息、状态与产物怎样交接](a2a-task-lifecycle.md)
- [Agent 遇到重复主题、坏链接和资料冲突怎么办？](agent-delivery-checklist.md)
- [草稿引错文章，沿执行记录去哪查？](agent-trace-debug.md)

## 原始资料

- [LangChain Subagents 官方文档](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents)
- [OpenAI Agents SDK 官方文档](https://openai.github.io/openai-agents-python/agents/)
- [Claude Code 子 Agent 官方文档](https://code.claude.com/docs/en/sub-agents)
- [LangGraph 仓库关注度数据](https://api.github.com/repos/langchain-ai/langgraph)
- [OpenAI Agents SDK 仓库关注度数据](https://api.github.com/repos/openai/openai-agents-python)
- [OpenTelemetry 多 Agent 工程案例](https://opentelemetry.io/blog/2026/agent-harness-genai-instrumentation/)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
