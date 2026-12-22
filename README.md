# Myown · 工程协作 Skills

这里整理了我用于工程和研究工作的 AI Agent skills，重点是学习工程判断、开展测试，并留下可追溯的执行记录。目前按不同声明名称收录 13 个在用 skill，另保留 1 个已停用的 `plan-progress-checkpoint` 目录供历史参考。

我希望这些记录能让人看清 Agent 做了什么、为什么这样做、结果有什么依据。以后修改实现或排查错误时，也能沿着文档找到相关代码、日志和验证结果。各个 skill 都要求分清已经验证的内容和仍需确认的问题。

## 分类导航

当前使用的技能按用途分为 9 类。点击名称可查看对应的 `SKILL.md`。

| 分类 | 数量 | 用途 |
| --- | ---: | --- |
| [项目理解与计划回归](#项目理解与计划回归) | 2 | 熟悉项目，恢复某份计划的目标、进展和下一步上下文 |
| [研究方向校准](#研究方向校准) | 1 | 检查局部成果对总目标的贡献，寻找遗漏的问题，比较下一轮投入 |
| [实现学习](#实现学习) | 1 | 从 Journal 追到代码、配置和测试，系统理解一次改动的具体实现 |
| [工程决策说明](#工程决策说明) | 1 | 根据仓库事实解释重要实现选择及其验证范围 |
| [代码风格与注释](#代码风格与注释) | 2 | 提供通用代码风格基线，以及测试注释的专项指导 |
| [文档结构与维护](#文档结构与维护) | 1 | 初始化或整理文档目录，记录项目约定，维护索引和引用 |
| [软件测试与 CI/CD](#软件测试与-cicd) | 3 | 设计与执行测试、梳理覆盖范围、分析流水线结果 |
| [执行结果记录](#执行结果记录) | 1 | 记录一次工作的实际成果、验收证据和未解决的问题 |
| [Agent 会话分析](#agent-会话分析) | 1 | 复盘 Agent 的执行过程，核对最终结论 |

`plan-progress-checkpoint` 不计入以上分类，原因见[停用说明](#为什么不再使用-plan-progress-checkpoint)。

## 项目理解与计划回归

重新熟悉整个项目时，用 `project-reentry-guide` 梳理背景；已经知道项目在做什么、只需要接着某份计划往下做时，用 `plan-reentry-guide` 恢复当前上下文。两者按需要选择，不要求依次使用，也不代替计划本身。

| Skill | 适用场景 | 主要产出 |
| --- | --- | --- |
| [project-reentry-guide](./project-reentry-guide/SKILL.md) | 离开项目一段时间后，重新了解目标、关键流程、术语和进展 | 项目回归指南，说明系统用途、已完成的工作、测试所能证明的内容、剩余问题和参考文档 |
| [plan-reentry-guide](./plan-reentry-guide/SKILL.md) | 回到某份正在推进的计划，恢复足够继续工作的上下文 | 带日期的计划回归指南，说明工作起因、当前进展、未解决的问题、下一步理由和阅读入口 |

## 研究方向校准

[research-direction-review](./research-direction-review/SKILL.md)（试用）适合连续做了几轮实验、准备决定下一轮投入时使用。Agent 默认每五轮从总目标重新提问，检查评估方法、适用条件与重复投入。每次复盘更新[交互式研究路线图](./research-direction-review/references/roadmap.md)，按轮次回看证据、原计划和实际选择。若复盘反复没有新发现或遗漏同类领域问题，可进一步[评估校准效果和专用化需求](./research-direction-review/references/effectiveness.md)。人工可以补充经验或反例，并最终决定方向。

## 实现学习

读完 Journal、知道这次做了什么之后，可以沿着对应版本的代码和测试继续学习具体实现。

| Skill | 适用场景 | 主要产出 |
| --- | --- | --- |
| [work-unit-implementation-walkthrough](./work-unit-implementation-walkthrough/SKILL.md) | 以 Journal 或变更报告为入口，逐项理解某个 Work Unit 的实现 | 学习路线、关键代码与 diff 讲解、具体运行示例、测试断言说明，以及可复用的工程做法 |

它先核对 Journal 与实际改动，整理需要理解的主题，再按调用关系或依赖顺序展开。每个实质要点都会得到讲解；简单部分简讲，复杂部分深入到关键调用、数据和状态变化。正文会把代码片段串进一个具体例子中，说明测试怎样检查这些行为，避免读者自己拼接分散的技术点。

实现学习文档按需单独生成，保留原 Journal 的结果和决策组织方式。没有历史代码或执行证据时，会标明缺口，不把当前代码当成当时实现，也不从 Journal 的章节顺序推测 Agent 的执行过程。这个 skill 的实际学习效果仍需后续使用检验。

## 工程决策说明

计划中的实现设想可能与当前仓库不完全一致。这里需要说明的是：发现了什么事实，它为什么影响任务，以及实际选择如何满足约定的要求。

| Skill | 适用场景 | 主要产出 |
| --- | --- | --- |
| [evidence-backed-execution-rationale](./evidence-backed-execution-rationale/SKILL.md) | 实现过程中或回看已有改动时，解释重要工程选择及其依据 | 仓库事实、由此发现的问题、实现选择、实际影响和验证范围之间的说明 |

这个 skill 由原来的 `evidence-backed-plan-executor` 调整而来，职责收敛到解释重要决策。它负责识别值得记录的决策，并说明怎样把理由写清楚；不规定统一的实现流程，也不接管进度或 Journal 的组织规则。需要边做边学时，可以补充工程原则和以后识别类似问题的线索；学习模式本身不要求自动暂停或提问。

## 代码风格与注释

[general-code-style](./general-code-style/SKILL.md) 是编码任务的跨语言通用基线，与当前仓库及适用的具体规范共同使用，为未被更具体规则覆盖的判断提供 fallback。

| 什么时候使用 | 主要产出 |
| --- | --- |
| 编写、修改或审查代码，需要通用风格基线时 | 符合当前项目约定的代码或审查建议；规则的判断与加载由 SKILL.md 承担，细则按需查阅 references/ |

**规则装配 · Code Style Resolution**

先了解当前修改涉及什么项目、语言、框架和目录，以及任务是在实现代码、处理注释还是做审查，才能判断哪些具体规则适用。General 在有无 Specific Skill 的两种情况下都参与：它提供通用基线，Specific 补充或覆盖适用范围内的具体规则。

```mermaid
flowchart TD
    task["当前编码任务<br/>明确要修改或审查的代码范围"] --> context["了解当前项目、受影响区域与任务<br/>Language / Ecosystem / Project Context / Task"]
    context --> local["读取仓库规则、已有惯例与工具配置<br/>机械格式以仓库 formatter / linter 为准"]
    context --> available{"当前 Skill catalog 是否提供<br/>匹配该区域与当前任务的 Specific Skill？"}
    available -->|Yes| specific["加入适用的 Specific Skill<br/>语言、生态、项目类型或任务专项<br/>如测试注释的 test-code-comments"]
    available -->|No| fallback["不添加 Specific Skill<br/>继续使用仓库规则与 General"]
    general["General Code Style<br/>两条分支都使用的通用基线"] --> combine
    local --> combine
    specific --> combine
    fallback --> combine
    combine["针对当前问题组合适用规则"] --> apply["互补规则共同适用<br/>冲突规则按优先级处理<br/>未覆盖的通用判断由 General 补位"]
```

**优先级（从高到低）**：Repository Rules → Repository Tooling → Specific Code-Style Skill → General Code Style。

读图时分清三个问题：

- **先了解什么？** 先确认当前代码的项目上下文和已有约束。语言、框架、项目类型和当前任务决定哪些 Specific Skill 值得匹配；同一仓库里的不同区域可以使用不同组合。
- **组合哪些规则？** General 提供通用基线，再叠加当前环境确实提供且适用的 Specific Skill；仓库规则与工具约束始终保留。识别到某种语言，不代表对应的 skill 一定存在，也不会自动创建或安装它。
- **发生冲突怎么办？** 针对同一个问题使用优先级更高的规则；不冲突的规则共同适用。某个 Specific Skill 的存在不会整体停用 General，未覆盖的通用问题仍由 General 补充。

例如，修改 Java + Spring Boot 后端时，若目录中确有相应技能，可以组合 General + Java + Spring Boot，并受仓库规则和工具配置约束；若只有 Java 技能，就组合 General + Java；若两者都没有，仍可使用仓库规则 + General，框架细节再依据项目文档与官方约定处理。这里描述的是组合方式，不表示这些技能已安装。

**当前可用的任务专项示例：测试代码注释**

本目录收录的 [test-code-comments](./test-code-comments/SKILL.md) 属于任务专项：为测试、fixture 或 test helper 新增、修改或审查注释时，将它与 General 组合。针对测试注释内容，它提供更具体的指导；General 继续补充未覆盖的通用原则。该 skill 自身也要求先遵守仓库和语言约定。

| 当前任务 | 与 General 的关系 |
| --- | --- |
| 新增、修改或审查测试、fixture、test helper 的注释或 docstring | 组合 General + test-code-comments；测试注释问题优先采用适用的专项指导 |
| 只编写或修改测试逻辑，未涉及注释工作 | 按测试实现任务选择所需技能，不因文件属于测试就强制加载 test-code-comments |
| 编写或审查生产代码注释 | 使用 General 与其他适用规范，test-code-comments 不接管这一范围 |

这里的优先是规则适用范围上的优先，不是“每次加载 General 都先调用 test-code-comments”。当前 General 没有写死这一技能的路径或调用步骤。由 Agent 根据任务和实际可用的技能选择组合；[OpenAI 官方文档](https://learn.chatgpt.com/docs/build-skills#how-chatgpt-and-codex-use-skills)说明，隐式选择依据任务与技能 description 的匹配，显式指定技能也是一种使用方式。

上述优先级表示**规则的覆盖关系**，不规定技能必须按这个次序加载。Agent 可以先读取 General 的入口，再根据其中的指引识别仓库约束和适用的 Specific Skill；最终执行代码时，仍以优先级更高的适用规则为准。README 说明这套关系，具体判断与按需加载由 SKILL.md 定义。

## 文档结构与维护

| Skill | 适用场景 | 主要产出 |
| --- | --- | --- |
| [general-docs-structure](./General-docs-structure/SKILL.md) | 首次建立文档目录，整理已有文档，或维护分类、归档与引用 | 按文档职责组织的目录、阅读索引、项目文档约定，以及迁移后更新的引用 |

它以 `architecture/`、`guides/`、`plans/`、`reports/` 和 `showcase/` 作为常用一级分类，再按用途、业务或阶段细分。只创建当前内容需要的目录，小项目可以保持扁平结构。报告按需区分执行记录、调查分析和学习讲解；文档完成或暂停不等于已经过时，不会因此自动归档。

**先遵守项目约定，再用通用方法补充空缺。** 初始化前会检查 `AGENTS.md`、README、贡献指南、文档构建配置和已有目录惯例。没有 `docs/README.md`，也不表示项目没有约定；已经声明的规则与从目录观察到的习惯需要分清。

首次建立结构时，把实际采用的分类、命名和维护方式记入项目已有的约定文件；后续调整约定时也同步更新。如果没有合适的维护位置，可在文档根目录的 `README.md` 中增加简短的“文档约定”。已有规则通过链接引用，避免在多处复制，也不把整个 skill 原样搬进项目。

项目形成具体约定后，这个 skill 仍可用于文档归类、索引维护和引用检查。整理时沿用项目规则，只调整本次需要的部分；文件迁移后更新相关链接，保留历史版本、日期和证据。它负责文档的组织与维护，`test-engineering-doc-mapper` 则负责核对测试文档与代码、测试及 CI 是否一致。

## 软件测试与 CI/CD

这组 skill 分别用于开展测试、编写测试文档和整理流水线结果，可按当前任务单独选择。

| Skill | 适用场景 | 主要产出 |
| --- | --- | --- |
| [agent-assisted-testing](./agent-assisted-testing/SKILL.md) | 设计、编写和执行测试，分析失败，补充回归测试或审计质量门禁 | 按模式生成项目与执行基线候选文档、风险与场景清单、测试代码、执行证据或质量报告 |
| [test-engineering-doc-mapper](./test-engineering-doc-mapper/SKILL.md) | 对照代码和测试，新建、更新、审计或合并测试工程文档 | 测试与架构、业务流程的对应关系，以及测试层级、依赖、断言、覆盖范围和 CI 门禁说明 |
| [ci-cd-agent-result-reporter](./ci-cd-agent-report/SKILL.md) | 运行或检查 CI/CD，整理测试、构建和部署结果，分析失败阶段 | 执行结果报告、阶段与门禁状态、失败分析、产物引用，可选 JSON 摘要 |

`agent-assisted-testing` 是我个人 Testing SOP 项目的一部分实现，基于 Agent-assisted Software Testing SOP v1.2 编写。它包含项目 Profile、执行 Baseline 和人工评审要求，使用前需要阅读对应模式的前置条件。

`test-engineering-doc-mapper` 会说明测试覆盖了哪些行为、用了哪些真实或替代依赖，以及哪些结论还没有证据。它主要负责文档核对，修改测试或 CI 需要另行明确任务。

## 执行结果记录

一次工作结束后，先让读者看清实际成果和验收情况，再通过引用找到详细证据。

| Skill | 适用场景 | 主要产出 |
| --- | --- | --- |
| [evidence-backed-work-unit-journal](./evidence-backed-work-unit-journal/SKILL.md) | 记录一次迁移、开发、修复、测试或重构的结果，也可精简已有记录 | 实际成果、与计划的差异、关键工程决策、验收证据、尚未验证的部分和下一步 |

默认一个 Work Unit 使用一份 Journal：Rationale Skill 提供“哪些决定值得解释、怎样解释”的内容规则，Journal Skill 提供结果和决策的组织规则。职责分开，不要求各自生成一个文件；精炼的 Rationale 直接写进 Journal 的 **Key Engineering Decisions**。

[Journal 模板](./evidence-backed-work-unit-journal/assets/work-unit-journal-template.md)采用以下阅读顺序，按内容合并或省略没有信息的章节：

```text
<work-unit>-journal.md
├── 1. Summary
├── 2. Execution Result
├── 3. Key Engineering Decisions
├── 4. Evidence
├── 5. Proof Boundary
├── 6. Next Step
└── Appendix（按需）
    ├── Detailed Rationale
    ├── raw commands
    ├── artifact metadata
    └── failure/recovery detail
```

正文让读者连贯地看到：这次要解决什么 → 最终怎么解决 → 为什么选择这样解决 → 有什么证据 → 证据能证明到哪。关键决策通常保留 1–3 条，写清“仓库事实 → 工程问题 → 决策与实际影响 → 验证及其边界”；没有实质决策时不凑数。学习模式可在决策旁补充简短的工程原则和识别线索。

| 情况 | 默认放置方式 |
| --- | --- |
| 普通 Work Unit | 关键决策直接放在 Journal 正文 |
| 复杂 Work Unit | 正文保留摘要，展开说明放在同一文件的 Appendix — Detailed Rationale |
| 影响超出本 Work Unit 的长期架构决策 | Journal 保留摘要并链接独立 ADR；新建或修改 ADR 应在任务范围内 |

例如，本轮 SSE contract test 为什么使用 fake Loop，适合直接记在 Journal；整个系统为什么采用 event sourcing，才可能值得独立 ADR。常规搜索、打开文件或换命令不逐项解释，有长期排障或恢复价值的细节再进附录。

详细日志、测试报告和已有决策说明按需链接，不默认再创建同名的 `rationale.md`。精简正文时保留追溯所需的原始信息，包括相关版本、执行环境和仍有影响的失败记录。Journal 的结论应能查回证据，生成了报告本身不代表任务已经通过验收。

## Agent 会话分析

用会话记录检查 Agent 如何处理一项请求，包括中途出错后怎样恢复、上下文压缩后有没有偏离目标。

| Skill | 适用场景 | 主要产出 |
| --- | --- | --- |
| [agent-session-trace-analyzer](./agent-session-trace-analyzer/SKILL.md) | 复盘工具调用、文件变更、失败恢复、上下文压缩和子 Agent 协作，核对任务完成情况 | 执行时间线、需求与证据对应表、验证质量分析，以及有来源的代码片段或 diff |

使用时提供会话记录、工具输出、相关代码或验证结果，并说明要分析哪一段。Journal 侧重一次工作的最终成果；会话分析会沿着可观察的记录还原执行过程，缺少证据的地方会明确标出。

## 为什么不再使用 plan-progress-checkpoint

**`plan-progress-checkpoint` 已退出当前使用方案，本地文件保留供历史参考。** 这次调整将重点放在工程判断、测试验证和执行记录上。

原来的 checkpoint 承担任务选择、范围维护和进度登记，也包含执行前的检查。重新梳理后，我认为这些职责可以放回计划、项目规则和已有任务记录中，没有必要再用一个独立 skill 作为计划与执行之间的中间层。

约束需要在执行之前明确，并在执行过程中持续遵守。例如，任务是“增加确定性的 SSE 契约测试，只修改测试层，不改变生产 API”，这些边界就应直接写进 Plan 和 Work Unit。Agent 选择实现方案时应检查是否符合约束，Review 再依据改动和证据核对结果。等越界改动完成后才靠 checkpoint 提醒，已经太晚。

当前采用以下分工：

| 层次 | 负责什么 |
| --- | --- |
| Architecture | 说明系统结构和长期设计依据，为计划提供背景 |
| Plan / Work Unit | 定义目标、范围、非目标、验收条件、依赖和本次任务的约束 |
| Global Rules / Repository Instructions | 规定长期适用的编码风格、测试框架、安全要求、依赖策略等规则 |
| Agent Execution | 在计划和规则内，根据当前仓库选择实现方法，完成授权范围内的工作与验证 |
| Execution Rationale | 规定关键决策如何从仓库事实解释到实现选择和验证边界，默认嵌入 Journal |
| Evidence / Review | 用测试、CI、日志或其他适当证据核对结果，判断是否满足验收要求 |
| Work Unit Journal | 在一份记录中组织实际成果、偏差、关键决策、证据和仍未解决的问题 |
| Plan Re-entry | 从计划和执行记录中恢复当前上下文，给出继续阅读和工作的入口 |

这些约束和说明贯穿实际工作，不是要求每次都依次调用的八个步骤。比如计划建议的旧 hook 已经不存在，Agent 可以在约定范围内寻找合适的接入位置，再用 Rationale 解释选择依据；如果必须改变任务边界或验收条件，应先明确处理这个冲突。

停用 checkpoint 后，进度仍记录在项目已有的计划清单、Issue 或任务台账中。执行任务的 Agent 按项目约定更新状态并链接证据，验收缺口保持可见。Rationale、Journal 和 Re-entry 各自提供说明，不另建一套进度系统。

长周期自动运行、多 Agent 协作或 CI 流程仍可能需要 checkpoint，保存“完成到哪里、下一步允许执行什么”等状态。这类需求适合由项目管理工具或工作流编排机制承担；当前这组核心技能不承担该职责。

[旧版 plan-progress-checkpoint 文件](./plan-progress-checkpoint/SKILL.md) 继续保留。Rationale 和 Journal 的职责说明已同步到当前分工；其他文件中尚存的 checkpoint 分工描述属于待同步的旧说明，不表示仍推荐启用它。

这些 skill 可以按需组合，不要求每次任务生成一整套文档。这次调整能否让记录更好读、更方便追溯，仍需要在后续实际使用中检验。

## 使用方式

1. 选择适合当前任务的 skill，阅读其 `SKILL.md`，确认适用范围和所需材料。
2. 按所用 Agent 工具的加载方式引入完整技能目录，保留其中已有的 `references/`、`assets/`、`scripts/` 和 `agents/`。
3. 提供目标仓库或材料，并说明本次要做什么、做到哪里、需要什么产出。

可以参考下面的请求，补上自己的项目材料：

- 使用 `general-docs-structure`，先检查这个项目已有的文档约定，再根据现有内容建立或整理文档目录。将本次采用的新约定写入已有维护位置；没有合适位置时写入文档根目录 README，并同步索引和受影响的引用。
- 使用 `test-code-comments`，对照这些测试、fixture 和 helper 的实现完善注释，说明测试意图、受控依赖、观察点及断言依据，保留原有测试行为。

- 使用 `work-unit-implementation-walkthrough`，以这份 Journal 为入口，核对对应版本的代码、diff 和测试。先给出完整学习路线，再逐项讲解本次改动的具体实现，用关键代码和一个具体例子串起运行过程，说明测试断言怎样验证结果。

- 按这份实施计划和仓库规则完成指定任务，依据验收结果更新已有任务记录。重要工程选择按 `evidence-backed-execution-rationale` 解释，并按 `evidence-backed-work-unit-journal` 将结果、关键决策和证据写进同一份 Journal；详细理由按需放入同文件附录。
- 使用 `evidence-backed-execution-rationale`，结合当前代码和测试解释这次依赖替换的依据、影响及验证范围，并补充相关工程原则。
- 使用 `evidence-backed-work-unit-journal`，把这份冗长记录改写为简短 Journal，保留实际成果、与计划的差异、关键决策、验收依据和未解决的问题，并链接原始证据。
- 使用 `plan-reentry-guide`，结合这份计划和近期 Journal，说明为什么做这项工作、进展到了哪里，以及下一步为什么先做这个任务。
- 用 `$research-direction-review` 复盘最近五轮。如果暂时放下当前方案，我们漏问了什么？下一轮还值得沿原路线做吗？
- 使用 `agent-assisted-testing` 的 design 模式，结合需求、现有测试和项目基线，整理当前功能的风险及候选测试场景。
- 使用 `test-engineering-doc-mapper`，对照代码、测试和 CI 检查这份测试说明，修正覆盖范围和依赖描述。
- 使用 `ci-cd-agent-result-reporter`，根据这次流水线日志和测试报告整理结果，说明失败原因及依据，列出未执行的阶段。
- 使用 `project-reentry-guide`，结合项目文档和近期报告，整理项目用途、主要流程、必要术语和当前问题，帮助我重新熟悉仓库。
- 使用 `agent-session-trace-analyzer`，分析这份会话记录，检查需求是否完成、上下文压缩后是否偏离目标，以及最终结论有无证据。

能执行哪些操作、获取哪些日志和产物，取决于 Agent 工具、可访问的材料和项目环境。具体规则见各技能的 `SKILL.md` 及其引用文件。

## 目录结构

下图列出技能入口文件；`plan-progress-checkpoint` 保留在本地作为历史参考，不再使用：

```text
.
├── README.md
├── agent-assisted-testing/
│   └── SKILL.md
├── agent-session-trace-analyzer/
│   └── SKILL.md
├── ci-cd-agent-report/
│   └── SKILL.md
├── evidence-backed-execution-rationale/
│   └── SKILL.md
├── evidence-backed-work-unit-journal/
│   └── SKILL.md
├── general-code-style/
│   └── SKILL.md
├── General-docs-structure/
│   └── SKILL.md
├── General-docs-structure-zh/  # 同名技能副本，不重复计数
│   └── SKILL.md
├── plan-progress-checkpoint/  # 不再使用，保留历史文件
│   └── SKILL.md
├── plan-reentry-guide/
│   └── SKILL.md
├── project-reentry-guide/
│   └── SKILL.md
├── research-direction-review/
│   └── SKILL.md
├── test-code-comments/
│   └── SKILL.md
├── test-engineering-doc-mapper/
│   └── SKILL.md
└── work-unit-implementation-walkthrough/
    └── SKILL.md
```

`ci-cd-agent-report` 声明的 skill 名称为 `ci-cd-agent-result-reporter`；`General-docs-structure` 声明的名称为 `general-docs-structure`。查找文件时以实际目录名为准，本文链接保留目录大小写。

`General-docs-structure-zh` 当前与 `General-docs-structure` 的 `SKILL.md` 内容相同，均为英文，且声明同一个 skill 名称。因此分类和数量只计一次，入口链接使用 `General-docs-structure`；两个目录均保留。

部分技能还附有以下资源：

| 资源 | 用途 |
| --- | --- |
| `references/` | 按需读取的规则、示例和补充说明 |
| `assets/` | 输出文档模板 |
| `scripts/` | 辅助脚本，例如测试清单收集脚本 |
| `agents/` | Agent 界面使用的技能元数据 |

## 补充阅读

- [Agent-assisted Testing 中文流程说明](./agent-assisted-testing/agent-assisted-testing%20README.md)
- [Agent Session Trace Analyzer 简介](./agent-session-trace-analyzer/README.md)
