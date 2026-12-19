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

### 关于记忆

- **Memory 不是存储，而是可被决策利用的外部状态**。衡量它的不是存了多少历史，而是历史到当前决策的通道通不通。→ [几万字都讲不明白的 Memory 架构与思考](https://mp.weixin.qq.com/s/bl77_Mb85C4AKe8h4__V6Q) `千问AI平台` [`AntData 转载`](https://mp.weixin.qq.com/s/iwhtcselOV6ui8PBbUPvEA) [`OceanBase 转载`](https://mp.weixin.qq.com/s/b_0KOiRzzrEb4hul-T7MKQ)
- **时间是一等维度**。bi-temporal + time-sliced recall 把「何时为真」变成检索与聚合的硬约束，而不是一个元数据字段。→ 同上
- **参数化与非参数化记忆的分别，在于写入成本落在哪**：训练时编进权重，还是在 commit 与 retrieve/inject 时付。后者的上限是接口带宽、检索聚合误差和 Policy 的学习。→ [参数化 Memory 漫谈](https://mp.weixin.qq.com/s/ZTg1bEd2Vx2h7TakM7060w) `阿里技术`
- **遗忘是要设计的特性，不是 bug**。光学压缩（DeepSeek-OCR）暗示了一种记忆分层：旧上下文渐进缩小重渲染，体面地衰减。→ [用 8500 字解析 DeepSeek OCR 与记忆系统](https://mp.weixin.qq.com/s/ki5Tq-kTnzadfTbiqEItOg) `OceanBase`

### 关于智能体

- **快慢思考拆成两个模型**：Thinker 负责规划，更便宜的 Actor 负责执行工具调用——2024 年做的，那时还没有 thinking 模型。→ [Chat2Graph · 推理机](https://github.com/TuGraph-family/chat2graph/blob/master/doc/zh-cn/principle/reasoner.md)
- **单主动多被动**：一个 Leader 把任务拆成子任务 DAG 交给多个 Expert，支持递归拆解与错误回注，而不是扁平的群聊。→ [Chat2Graph · Leader](https://github.com/TuGraph-family/chat2graph/blob/master/doc/zh-cn/principle/leader.md)
- **Less structure**：工作流应该被搜索和优化出来——在声明式配置上跑 MCTS、逐层做上下文工程——而不是手写 SOP。→ [Chat2Graph · 工作流自动生成](https://github.com/TuGraph-family/chat2graph/blob/master/doc/zh-cn/principle/workflow_generator.md)，我带的 [OSPP 2025 项目](https://summer.ospp.ac.cn/2025/org/prodetail/257280066)
- **研究本身就是一个 agent loop**：可证伪的假设 → 实验 → judge + verifier → 归因。失败的实验也是记忆，是下一轮假设的经验回放。

<sub>其余的 Chat2Graph 设计文档：[概览](https://github.com/TuGraph-family/chat2graph/blob/master/doc/zh-cn/principle/overview.md) · [记忆系统（DIKW 分层）](https://github.com/TuGraph-family/chat2graph/blob/master/doc/zh-cn/principle/memory.md)</sub>

### 关于 RSI

- **记忆是通往 RSI 的钥匙**。
- **生成与验证的不对称，是一切以智能为目标的系统可 scaling 的充要条件**：（1）我们需要设计自己的形式化验证语言，并基于它们写成 verifier；（2）新增的算力能不能变成改进，取决于 verifier 能不能跟着生成一起规模化。→ [可规模化的 Verifier 是 RSI 的核心](https://mp.weixin.qq.com/s/Xr9XOivxSeLlcl_PMh_F7g) `阿里技术`
- **RSI 的精髓是每次裁决都沉淀，并且只往一个方向走**：人的记忆 → 评审意见 → 取舍与案例 → 机器门禁 → 退休。人只在最左端出手一次，之后对所有 agent 生效；写在散文里的规则不算数，只有会被机器执行的规则才通到下一次决策。
- **RSI 不是无人系统**：人判断取舍，机器和 agent 准备证据。token 比人的注意力便宜得多，放大倍数来自沉淀，而不是来自人判断得更多——并行度随 token 涨，人的判断次数不能同比涨。
- **裁判自己会变成被优化的目标**。改实现的同时改「证明它正确的东西」必须显式声明；评测先要分得出已知更差的对照，否则是在噪声上优化。门禁只守说得清的不变量，把「更聪明」做成门禁只会诱导刷指标。
- **机制自己也吃预算**：同类问题第二次出现才建，建时写明退休条件，加一个退一个。自改进系统最常见的死法是流程越改越复杂，复杂到评估不了。
- **放大倍数会稀释 taste**。动力来自现实摩擦和人的不满，不来自 RSI 本身；没有机制能制造「想要」，机制只能保证人与现实的接触不被优化掉。先展示后问，人的决定只有四种：选、否决、放行、退休。
- **我们已经初步建立了 RSI 系统**，你可以通过我的 GitHub profile commit 热图看出来（最近几周提交了一千多个 commits）。相关技术保密。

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
