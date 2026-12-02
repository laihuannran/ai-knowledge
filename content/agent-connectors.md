# Agent 连接器是什么？从 GitHub 授权到读 PR

> 你想让助手写一份 PR 周报。它先要能连到 GitHub，还要知道用哪个账号、能读哪些仓库、可以调用什么工具。连接器把这些环节接到一起。

专题：应用技术栈 · 整理于 2026-12-02

## 先说这篇在讲什么

你想让助手写一份 PR 周报。它先要能连到 GitHub，还要知道用哪个账号、能读哪些仓库、可以调用什么工具。连接器把这些环节接到一起。

## 先看一个具体例子

周报助手只需要读 PR 和提交记录，给它分配这两项工具，再用授权账号验证仓库范围。

## 遇到陌生概念，可以先读

<details><summary>展开前置阅读建议</summary>

- [多个部门共用工具，MCP 网关管什么？](mcp-gateway.md)

</details>

## 先用一个类比理解

给周报编辑一张只允许查资料的工作证，再告诉他哪些仓库可以看。

类比只帮助建立直觉，不等同于完整机制。

## 一图看懂

![你想让助手写一份 PR 周报。它先要能连到 GitHub，还要知道用哪个账号、能读哪些仓库、可以调用什么工具。连接器把这些环节接到一起。](../dist/diagrams/agent-connectors.svg)

## 先认清界面里的三个东西

GitHub 连接器定义一组操作，例如读仓库、查 Issue、读 PR。账号连接记录某位用户或工作空间用什么身份访问 GitHub。Agent 的资源配置再决定这次可以用哪些工具。看到“未连接”和“11 个工具”可以同时成立：工具已经定义，账号授权还没完成。

## 从浏览器授权走到一次 PR 查询

用户在浏览器选择账号并完成授权。平台在后端保存账号连接和凭据。助手收到“总结本周合并的 PR”后，运行时先按当前用户和 Agent 配置选定连接，再调用读取工具。工具业务参数包含仓库和筛选条件，凭据由后端按访问策略使用。返回的标题、状态和链接供助手整理。

## Composio：工具包、授权账号和会话

Composio 把这三项分为 Toolkit、Connected Account 和 Session。工具包定义工具与参数，账号连接保存授权，会话可选择账号并限制暴露的工具。官方文档也列出了续期、停用和撤销相关操作。适合参考中台怎样组织连接器目录。

## GitHub MCP Server：把 PR API 封装成工具

官方实现按仓库、Issue、PR 等组织工具集。可配置启用哪些工具或采用只读模式。读 PR 源码时，可以顺着工具定义、参数解析、调用 GitHub API、构造结果这几步走。只读工具仍需遵守 GitHub 的账户与仓库权限。

## n8n：把凭据配置和执行节点分开

GitHub OAuth 凭据源码声明授权地址、Token 地址和授权范围。凭据定义决定界面字段与认证方式，节点用绑定的凭据发起请求。这个例子适合了解配置怎样进入运行时。实际对接时按业务需要申请范围。

## MCP、Skill 和连接器怎样配合

连接器管理接入和账号，MCP 可以作为运行时调用工具的协议。Skill 写 PR 周报的步骤，比如先查合并记录，再按模块归类，最后附出处。连接器也可以封装 HTTP API，具体取决于应用实现。

## 给可读不可写的 PR 助手做验收

先用授权账号查一个可访问的仓库，再尝试查询无权访问的仓库，最后撤销授权后重跑。核对工具配置限制了写操作，后端仍校验每次调用和账号归属，失败时说明重新授权或请求访问。日志保留请求编号、工具名和结果类别，避免写入凭据。

## 哪些项目用来参考

GitHub API 查询快照，2026-12-02：n8n 212,786 Star，GitHub MCP Server 34,903 Star，Composio 31,393 Star。数值反映仓库关注度。本文对照官方源码和文档，PR 周报是说明用案例。

## 读完先记住这一句

工具配置决定能提哪些操作，账号和资源授权决定本次调用能否执行。

## 常见误区

看到工具已配置就认为任意账号能访问。执行前要校验所选账号和目标仓库。

## 想一想

连接器有 11 个工具，Agent 是否都能调用？

<details><summary>查看解释</summary>

看本 Agent 分配的工具范围、所选账号和目标资源权限。

</details>

## 关联阅读

- [Agent 怎样接工具、请同伴帮忙、按步骤做事？认识 MCP、A2A 和 Skills](stack-protocols.md)
- [Skills 加载：把工作知识按需送入上下文](skills-loading.md)
- [同一个查文章功能，怎么接到模型和 MCP？](agent-tool-openapi.md)

## 原始资料

- [Composio 工具包](https://docs.composio.dev/docs/toolkits)
- [Composio 账号授权](https://docs.composio.dev/docs/auth-configuration/connected-accounts)
- [Composio 会话连接](https://docs.composio.dev/docs/sessions/connections)
- [GitHub MCP Server](https://github.com/github/github-mcp-server)
- [GitHub PR 工具源码](https://github.com/github/github-mcp-server/blob/main/pkg/github/pullrequests.go)
- [n8n GitHub OAuth 凭据源码](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/credentials/GithubOAuth2Api.credentials.ts)
- [n8n 凭据开发文档](https://docs.n8n.io/connect/create-nodes/build-your-node/reference/credentials-files.md)

原创讲解；图示和类比经过简化，数字示例不代表实测。工具功能以对应版本官方资料为准。
