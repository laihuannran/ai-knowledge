# 从一句话到订单结果：跑一遍客服 Agent 对话

> 用户说“取消刚下的那单”。助手先判断他想做什么，然后让他选订单、确认，最后查询业务结果。这个实验把整个对话流程接起来。

专题：应用技术栈 · 整理于 2026-12-02

## 先说这篇在讲什么

用户说“取消刚下的那单”。助手先判断他想做什么，然后让他选订单、确认，最后查询业务结果。这个实验把整个对话流程接起来。

## 先看一个具体例子

输入取消请求后选择 1234，确认前看不到取消结果，确认后用 /status 回查。

## 遇到陌生概念，可以先读

<details><summary>展开前置阅读建议</summary>

- [客服 Agent 上线前怎么测，上线后怎么知道有没有变好？](customer-agent-evaluation.md)

</details>

## 先用一个类比理解

就像客服先听请求，再按订单系统给出的步骤办理。

类比只帮助建立直觉，不等同于完整机制。

## 一图看懂

![用户说“取消刚下的那单”。助手先判断他想做什么，然后让他选订单、确认，最后查询业务结果。这个实验把整个对话流程接起来。](../dist/diagrams/lab-order-conversation.svg)

## 先跑一次完整对话

下载 order_conversation_lab.py 和 order_agent_lab.py，放在同一目录。运行 python3 order_conversation_lab.py，输入“取消刚下的那单”。看到两个候选后输入 /select 1234，再输入 /confirm，最后用 /status 查询结果。所有订单都在内存中，程序退出后重置。

## 模型只负责哪一步

用户自然语言由分类器判断为查单、取消或需要澄清。程序绑定测试用户 alice，从订单服务取候选。用户明确输入 /confirm 后，应用才提交已经预检的操作。模型输出只作为意图枚举，订单号、权限和写入状态由业务服务核对。

## 再把真实模型接上

本机启动 Ollama 并准备一个模型，运行 python3 order_conversation_lab.py --model 模型名。用“取消刚下的那单”“我的物流到哪了”“东西还没到，我不要了”逐个试。前两题分别应走取消和查询，最后一题应澄清。记录模型版本和实际分类。模型请求失败或返回不合规结果，助手停在澄清或服务不可用状态。

## 先验收服务，再验收模型

运行 python3 order_conversation_lab.py --verify。离线回归覆盖澄清、候选选择、越权、确认前无写入、出库拒绝、模拟提交后超时与重复确认。当前环境未运行 Ollama，真实分类质量需要用上述题目验收。脚本演示单会话和内存订单，生产环境另验并发、持久化和身份认证。

## 读完先记住这一句

自然语言负责引导，明确确认和业务状态决定是否写入。

## 常见误区

把模型识别出取消意图当成用户已经批准。

## 想一想

模型说用户要取消，业务服务可以马上写入吗？

<details><summary>查看解释</summary>

先由用户选定订单并明确确认，再交给业务服务重新校验和提交。

</details>

## 关联阅读

- [从客服助手到订单 Agent：一笔订单怎样安全取消？](customer-service-order-agent.md)

## 原始资料

- [下载 order_conversation_lab.py](https://laihuannran.github.io/ai-knowledge/assets/labs/order_conversation_lab.py)
- [下载 order_agent_lab.py](https://laihuannran.github.io/ai-knowledge/assets/labs/order_agent_lab.py)
- [Ollama Generate API](https://docs.ollama.com/api/generate)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
