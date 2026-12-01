# 同一个查文章功能，怎么接到模型和 MCP？

> 编辑助手需要按主题查文章。可以直接调现成 HTTP 服务，也可以由 MCP Server 把同一服务包装成工具。

专题：应用技术栈 · 整理于 2026-12-01

## 先说这篇在讲什么

编辑助手需要按主题查文章。可以直接调现成 HTTP 服务，也可以由 MCP Server 把同一服务包装成工具。

## 先看一个具体例子

沿着同一条查文章请求，标出谁提出调用、谁真的发 HTTP 请求。

## 遇到陌生概念，可以先读

<details><summary>展开前置阅读建议</summary>

- [关掉审稿页再打开，Agent 任务怎样接着走？](agent-review-resume.md)

</details>

## 先用一个类比理解

想象编辑部把一份草稿连同处理记录交给下一位编辑。

类比只帮助建立直觉，不等同于完整机制。

## 一图看懂

![编辑助手需要按主题查文章。可以直接调现成 HTTP 服务，也可以由 MCP Server 把同一服务包装成工具。](../dist/diagrams/agent-tool-openapi.svg)

## HTTP 服务与 OpenAPI

假设已有 GET /articles?topic=Hermes。OpenAPI 文档可以说明路径、topic 参数类型、鉴权和返回字段。运行时仍由应用发 HTTP 请求，并检查结果或错误。

## 直接调用的路径

向模型声明一个 search_articles 工具，参数 topic 是字符串。模型提出调用后，应用校验参数及访问权限，发 GET 请求，再把结果交回模型。

## 走 MCP 的路径

MCP Server 将 search_articles 暴露成工具。客户端发现工具并调用，服务端检查权限，转调同一个 HTTP 服务。模型和工具之间的参数映射仍由应用或客户端负责。

## 用同一组输入对查

拿 Hermes、空主题、无权限账号各跑一次。比较两条路径返回的结果、错误类型和授权决策。

## 读完先记住这一句

应用需要读懂接口描述、验证请求并执行调用。

## 常见误区

界面显示成功后，仍要核对服务端状态与实际记录。

## 想一想

有 OpenAPI 文档就会自动调用服务吗？

<details><summary>查看解释</summary>

应用需要读懂接口描述、验证请求并执行调用。

</details>

## 关联阅读

- [关掉审稿页再打开，Agent 任务怎样接着走？](agent-review-resume.md)

## 原始资料

- [OpenAPI 规范](https://spec.openapis.org/oas/v3.1.1.html)
- [MCP 规范仓库](https://github.com/modelcontextprotocol/modelcontextprotocol)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
