<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/hero-compact-dark.svg">
  <source media="(max-width: 640px)" srcset="assets/hero-compact-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="Appointat: Generate ≠ Verify — LLM 记忆系统、RSI（自进化），以及 LLM × Graph 的探索与实现" src="assets/hero-light.svg" width="100%">
</picture>

<a href="https://github.com/camel-ai/camel"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-code-dark.svg"><img alt="Code · Camel.AI" src="assets/btn-code-light.svg" height="32"></picture></a> <a href="https://arxiv.org/abs/2612.18082"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-paper-dark.svg"><img alt="Paper · CAMEL Framework (arXiv)" src="assets/btn-paper-light.svg" height="32"></picture></a> <a href="#02-看法与文章"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-essays-dark.svg"><img alt="Essays · 公众号" src="assets/btn-essays-light.svg" height="32"></picture></a> <a href="https://appointat.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-site-dark.svg"><img alt="Site · appointat.github.io" src="assets/btn-site-light.svg" height="32"></picture></a>

我为蚂蚁阿福 app 做 LLM 记忆系统，还为它训练了决策模型。现在是算法工程师，以前是 Infra 工程师，再往前是 AI Agent 工程师。奇妙的旅程……

## `01` 开源与论文

| 项目 | 我做了什么 |
| --- | --- |
| [**Chat2Graph**](https://github.com/TuGraph-family/chat2graph)<br><sub>基于全Graph结构构建的Agentic System</sub> | **第一贡献者**（commits 与代码行均第一）；OSPP 2025 导师 |
| [**CAMEL-AI**](https://github.com/camel-ai/camel)<br><sub>Multi-Agent框架</sub> | **核心维护者**，2023–2024；论文 [**CAMEL Framework**](https://arxiv.org/abs/2612.18082) 作者之一（arXiv，2026-12）；主导 [Mixture-of-Agents 设计](https://github.com/camel-ai/multi-agent-streamlit-ui/blob/feature/multi-agent/design_docs/concept_of_multi_agent_system.md) |
| [**DB-GPT**](https://github.com/eosphoros-ai/DB-GPT)<br><sub>Agentic AI 数据助手</sub> | **GraphRAG 模块维护者**，2024 |
| [**Apache GeaFlow (incubating)**](https://github.com/apache/geaflow)<br><sub>流式图计算引擎</sub> | 贡献了 [**CASTS**](https://github.com/apache/geaflow/pull/737)，一个在大规模图遍历上跑的 LLM 推理算子 |

<sub>其他：[CAMEL-Scale](https://github.com/camel-ai/camel-scale)，自动伸缩的 Agent 框架，支持在短期内快速 scaling agents 数量 · [Magpie](https://github.com/yetone/magpie)，[修复 Codex 代理 bug](https://github.com/yetone/magpie/commit/abdc4b113dc8bf2e1e9951d5b1ee0a4bfee784e9)（[#1700](https://github.com/yetone/magpie/issues/1700)），随 v0.1.1220 发布 · [LeAgent](https://github.com/Appointat/LeAgent)，2023 年的早期 RAG 聊天机器人，回答里带出处，出现在 RAG 概念火起来之前</sub>

## `02` 看法与文章

**记忆不是存储，而是可被决策利用的外部状态。**<br>
时间是一等维度；遗忘是要设计的特性，不是 bug。<br>
<sub>→ [几万字都讲不明白的 Memory 架构与思考](https://mp.weixin.qq.com/s/bl77_Mb85C4AKe8h4__V6Q) `千问AI平台` [`AntData 转载`](https://mp.weixin.qq.com/s/iwhtcselOV6ui8PBbUPvEA) [`OceanBase 转载`](https://mp.weixin.qq.com/s/b_0KOiRzzrEb4hul-T7MKQ) · [参数化 Memory 漫谈](https://mp.weixin.qq.com/s/ZTg1bEd2Vx2h7TakM7060w) `阿里技术` · [用 8500 字解析 DeepSeek OCR 与记忆系统](https://mp.weixin.qq.com/s/ki5Tq-kTnzadfTbiqEItOg) `OceanBase`</sub>

**工作流应该被搜索和优化出来，而不是手写 SOP。**<br>
Thinker 规划，更便宜的 Actor 执行；一个 Leader 把任务拆成子任务 DAG，交给多个 Expert。<br>
<sub>→ Chat2Graph 设计文档：[概览](https://github.com/TuGraph-family/chat2graph/blob/master/doc/zh-cn/principle/overview.md) · [记忆系统](https://github.com/TuGraph-family/chat2graph/blob/master/doc/zh-cn/principle/memory.md) · [推理机](https://github.com/TuGraph-family/chat2graph/blob/master/doc/zh-cn/principle/reasoner.md) · [Leader](https://github.com/TuGraph-family/chat2graph/blob/master/doc/zh-cn/principle/leader.md) · [工作流自动生成](https://github.com/TuGraph-family/chat2graph/blob/master/doc/zh-cn/principle/workflow_generator.md) · 我带的 [OSPP 2025 项目](https://summer.ospp.ac.cn/2025/org/prodetail/257280066)</sub>

**生成与验证的不对称，是系统可 scaling 的充要条件。**<br>
记忆是通往 RSI 的钥匙：每次裁决都沉淀成机器会执行的规则。<br>
<sub>→ [可规模化的 Verifier 是 RSI 的核心：通过实战讲述如何使用形式化验证与 Critic Model 驾驭 Agent Swarm](https://mp.weixin.qq.com/s/Xr9XOivxSeLlcl_PMh_F7g) `阿里技术`</sub>

每条看法的完整论证、图和例子在 **[appointat.github.io](https://appointat.github.io/)**。

## `03` 背景

- 蚂蚁集团实习，2024–2025
- Synopsys/Ansys 算法实习，2023

## `04` 奖项

- 蚂蚁集团 AI X-STAR（AI先锋奖），2026
- 蚂蚁集团开源先锋奖，2024
- [美国大学生数学建模竞赛（MCM/ICM）2022](https://www.contest.comap.com/undergraduate/contests/mcm/contests/2022/results) 特等奖 Outstanding Winner（前 0.16%）
- 校长奖学金，2022
- 国家奖学金，2022
- 上海市优秀毕业生，2024

📫 appointat@gmail.com
