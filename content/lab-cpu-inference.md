# 实测长短输入：小 Transformer 第一次生成等多久？

> 用同一个训练好的小 Transformer 在 CPU 生成两段等长输出，比较短输入和长输入的计时。

专题：推理设施 · 整理于 2026-12-01

## 先说这篇在讲什么

用同一个训练好的小 Transformer 在 CPU 生成两段等长输出，比较短输入和长输入的计时。

## 先看一个具体例子

两种输入都生成 12 个字符，用首字符和总耗时比较。

## 遇到陌生概念，可以先读

<details><summary>展开前置阅读建议</summary>

- [同一个模型收到长短两份输入，时间花在哪？](lab-inference.md)

</details>

## 先用一个类比理解

两种输入都生成 12 个字符，用首字符和总耗时比较。

类比只帮助建立直觉，不等同于完整机制。

## 一图看懂

![用同一个训练好的小 Transformer 在 CPU 生成两段等长输出，比较短输入和长输入的计时。](../dist/diagrams/lab-cpu-inference.svg)

## 把其他条件固定

运行文末脚本。训练完成后，用同一个模型、同一生成方法和 12 个输出字符比较 6 与 71 个输入 token。每组先预热，再跑 7 次取中位数。

## 读取真实计时

本次在 arm64 CPU 与 PyTorch 2.9.0 上测得，短输入首字符 0.054 ms、总生成 0.832 ms。长输入首字符 0.173 ms、总生成 2.234 ms。计时覆盖本进程模型计算和生成循环。

## 再往生产引擎验证

模型每一步重算输入序列。本实验不涉及 GPU、KV Cache、HTTP 或并发。真实服务可以沿前置 Ollama 实验另采加载、输入处理、流式等待与输出速度，记录设备与模型版本。

## 读完先记住这一句

用真实服务、目标硬件和代表性流量重新测量。

## 常见误区

核对示例所用的环境与数据，再判断结果能否用于你的场景。

## 想一想

本机 CPU 的计时能当成生产 GPU 指标吗？

<details><summary>查看解释</summary>

用真实服务、目标硬件和代表性流量重新测量。

</details>

## 关联阅读

- [同一个模型收到长短两份输入，时间花在哪？](lab-inference.md)

## 原始资料

- [下载 PyTorch 实验](https://laihuannran.github.io/ai-knowledge/assets/labs/tiny_transformer.py)
- [本次实测原始记录](https://laihuannran.github.io/ai-knowledge/assets/labs/tiny-transformer-sample.jsonl)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
