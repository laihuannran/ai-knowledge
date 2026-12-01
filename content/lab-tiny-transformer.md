# 用 PyTorch 在 CPU 上训练一个小 Transformer

> 用一个带因果注意力的小网络，实际跑 100 步训练，记录损失和续写的变化。

专题：训练与对齐 · 整理于 2026-12-01

## 先说这篇在讲什么

用一个带因果注意力的小网络，实际跑 100 步训练，记录损失和续写的变化。

## 先看一个具体例子

用固定种子运行，比较训练前与第 100 步的探针损失。

## 遇到陌生概念，可以先读

<details><summary>展开前置阅读建议</summary>

- [动手实验：从字元统计到一个会续写的小模型](lab-train.md)

</details>

## 先用一个类比理解

用固定种子运行，比较训练前与第 100 步的探针损失。

类比只帮助建立直觉，不等同于完整机制。

## 一图看懂

![用一个带因果注意力的小网络，实际跑 100 步训练，记录损失和续写的变化。](../dist/diagrams/lab-tiny-transformer.svg)

## 准备模型和材料

下载 tiny_transformer.py，在能导入 PyTorch 的 Python 环境中运行 python3 tiny_transformer.py。模型宽度 32，注意力 4 头，使用字符 token。训练材料是一行重复的编辑主题句子。

## 看实际运行记录

arm64 CPU、PyTorch 2.9.0、单线程和种子 7。探针损失从 3.1448 降到第 25 步 1.9676、第 50 步 1.4311、第 100 步 0.9223。文末 JSONL 保留前后续写和环境。

## 看懂结果的范围

探针来自训练材料，用于观察模型是否学到这份语料。续写仍不连贯。要测试泛化，应添加独立的验证语料，并另外报告验证损失。

## 读完先记住这一句

要用训练时没见过的材料再验证。

## 常见误区

核对示例所用的环境与数据，再判断结果能否用于你的场景。

## 想一想

训练损失下降就能说明模型能读新文章吗？

<details><summary>查看解释</summary>

要用训练时没见过的材料再验证。

</details>

## 关联阅读

- [动手实验：从字元统计到一个会续写的小模型](lab-train.md)

## 原始资料

- [下载 PyTorch 实验](https://laihuannran.github.io/ai-knowledge/assets/labs/tiny_transformer.py)
- [本次实测原始记录](https://laihuannran.github.io/ai-knowledge/assets/labs/tiny-transformer-sample.jsonl)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
