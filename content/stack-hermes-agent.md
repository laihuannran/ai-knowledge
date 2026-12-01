# Hermes Agent 怎样记住偏好、复用技能和定时执行

> 沿着一份 AI 周报，认识个人 Agent 的模型、记忆、技能与调度。

专题：应用技术栈 · 整理于 2026-12-01

## 先说这篇在讲什么

假设你想每周收到一份带出处的 AI 行业周报。Hermes Agent 可以按时启动任务，读取你关注的主题，按整理步骤调用搜索工具，最后交出草稿。

## 先看一个具体例子

给周报任务配置只读资料来源和草稿输出，抽查每条新闻是否有可打开的官方出处。

## 遇到陌生概念，可以先读

<details><summary>展开前置阅读建议</summary>

- [Agent 和工作流：从回答问题到执行任务](agent.md)

</details>

## 先用一个类比理解

像一项写进日历的编辑任务，偏好记录说明关注什么，编辑手册说明怎样整理。

类比只帮助建立直觉，不等同于完整机制。

## 一图看懂

![沿着一份 AI 周报，认识个人 Agent 的模型、记忆、技能与调度。](../dist/diagrams/stack-hermes-agent.svg)

## 模型负责判断，运行层负责执行

Hermes Agent 是 Nous Research 提供的开源个人 Agent，可以接入不同的模型服务。模型决定下一步需要什么工具，运行层执行调用，把结果交回模型，并管理会话和任务。Hermes 3 和 Hermes 4 是同一团队发布的模型系列，属于模型层。

## 一份周报是怎样跑起来的

每周一，定时任务启动一次周报整理。Agent 可以读取你保存的关注主题，按 Skill 里的步骤查找官方公告、合并重复新闻，并附上来源链接。最后它生成草稿，供你核对日期和原始出处。

## 记忆保存偏好，Skill 保存做法

记忆可以保存「我关注推理成本」。Skill 可以写明「先查官方发布，再按发布日期排序」。工具提供实际的搜索或读取能力，定时任务负责在指定时间启动。下一周仍然需要调用工具获取新资料。

## 和 LangGraph、Dify 一起看

Hermes Agent 提供可以部署使用的个人助手。LangGraph 提供开发有状态执行流程的框架。Dify 提供可视化构建 AI 应用与工作流的平台。三者分别对应直接使用助手、按代码组织执行流程、在平台里搭建应用。

## 放在一起对比

| 项目 | 主要职责 |
| --- | --- |
| Hermes Agent | 部署个人助手并运行任务 |
| LangGraph | 用代码组织有状态的执行流程 |
| Dify | 可视化搭建 AI 应用与工作流 |

## 读完先记住这一句

模型负责判断，记忆保存偏好，Skill 保存步骤，运行层调度任务并执行工具。

## 常见误区

把定时执行等同于结果正确。调度只能启动任务，资料检索、日期判断和引用仍需核对。

## 想一想

下周想换一个模型，还需要重写周报整理步骤吗？

<details><summary>查看解释</summary>

可以保留 Skill 和任务配置，再验证新模型能否正确使用已配置的工具。

</details>

## 关联阅读

- [Harness：让模型持续工作的运行环境](harness-runtime.md)
- [Skills 加载：把工作知识按需送入上下文](skills-loading.md)
- [LangGraph：把工单处理变成可以解释的状态图](stack-langgraph-state.md)
- [Dify、n8n 与 Flowise：画出来的流程并不是同一种系统](stack-lowcode.md)

## 原始资料

- [Hermes Agent 官方仓库](https://github.com/NousResearch/hermes-agent)
- [Hermes Agent 官方文档](https://hermes-agent.nousresearch.com/docs/)
- [Nous Research 发布目录](https://nousresearch.com/releases)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
