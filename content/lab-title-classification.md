# 给文章自动分类，规则和小分类器各能答对几道？

> 把同一批标题分成 Agent、推理和训练。先比较关键词规则和朴素贝叶斯，再用相同办法加入向量或大模型。

专题：AI 基础 · 整理于 2026-12-01

## 先说这篇在讲什么

把同一批标题分成 Agent、推理和训练。先比较关键词规则和朴素贝叶斯，再用相同办法加入向量或大模型。

## 先看一个具体例子

把 inference cache throughput 交给两种方法，查为什么一个不分类，一个判为推理。

## 遇到陌生概念，可以先读

<details><summary>展开前置阅读建议</summary>

- [动手实验：回归、分类和聚类各解决什么问题](lab-ml.md)

</details>

## 先用一个类比理解

把 inference cache throughput 交给两种方法，查为什么一个不分类，一个判为推理。

类比只帮助建立直觉，不等同于完整机制。

## 一图看懂

![把同一批标题分成 Agent、推理和训练。先比较关键词规则和朴素贝叶斯，再用相同办法加入向量或大模型。](../dist/diagrams/lab-title-classification.svg)

## 先固定题目再选模型

下载 classify_lab.py 后运行 python3 classify_lab.py。内置 9 个英文训练标题和 6 个独立测试标题。规则按 agent、gpu、training 三个触发词判断；朴素贝叶斯从训练标题学习每类的词频。

## 本机实测结果

规则答对 2/6，其余四条返回 unknown；词频分类器答对 6/6。脚本对同一组题循环计时，并记录每条预测。样例是人工构造，结果只说明这批小题的差异。

## 怎样扩展成四种方法同题对照

用实际文章按时间切出训练和测试集。规则、词频、向量近邻、大模型都用同样的标签集合，记录未知类别、准确率、延迟和每千条成本。向量和大模型列目前提供对照设计，未运行。

## 读完先记住这一句

用真实标题、混合主题和未知类别复测，再决定如何处理低置信度结果。

## 常见误区

把小样例的结果直接用于生产。部署前用真实业务样本和运行条件复核。

## 想一想

这六题全对，就可以用来给整个知识站分类吗？

<details><summary>查看解释</summary>

用真实标题、混合主题和未知类别复测，再决定如何处理低置信度结果。

</details>

## 关联阅读

- [动手实验：回归、分类和聚类各解决什么问题](lab-ml.md)

## 原始资料

- [下载分类实验](https://laihuannran.github.io/ai-knowledge/assets/labs/classify_lab.py)
- [本机运行记录](https://laihuannran.github.io/ai-knowledge/assets/labs/classify-sample.jsonl)
- [Microsoft ML for Beginners](https://github.com/microsoft/ML-For-Beginners)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
