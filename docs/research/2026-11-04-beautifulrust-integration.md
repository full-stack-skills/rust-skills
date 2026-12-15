# BeautifulRust 分析与整合

分析日期：2026-11-04。上游：https://github.com/morganlinton/BeautifulRust 。本次读取固定提交 `edd3e86087eda07983251056508fe3b8856d85d7`；未安装上游技能或 MCP，未修改 research/，未提交推送。沿用本包 29 个技能入口，不新增重复技能。

## 一、三个技能的实际价值

| 上游技能 | 方法与优势 | 现有承接位置 |
|---|---|---|
| rust-best-practices | 五类 Rust 指南的任务化摘要；区分应用/库；借用错误修复顺序；类型约束、错误链、工具门禁；按框架调整通用规范 | rust-stable 的 contextual-ownership、rust-style-clippy 的 contextual-lint-policy |
| rust-review | 先定范围、工具和 MSRV，再按正确性/错误/API/可读性审查；每条发现给位置、规则、后果和最小修复；专门检查 trait 契约和 ECS 运行时问题 | rust-code-review 的 contextual-review |
| rust-port | 先提取可观察行为，先迁移测试，再设计 Rust API；提供 C/C++/Python/Go/JS/TS 语义映射和短迁移说明 | rust-by-example 的 behavior-preserving-port；Java 正式迁移仍由原有专门技能负责 |

优势来自短主流程、具体反例、参考资料按需加载，以及任务级评分，而非三个名字本身。本包原有并发、数据库、FFI、可观测性、项目拓扑、依赖治理、Java 逐对象迁移等领域更细；复制三个宽泛入口会造成路由重叠和规则冲突。

上游附带多个技能评估任务、逐条 grader、文档代码块编译脚本、实际触发 lint 的负例，以及 MCP 和插件打包支持。它不只是三份 Markdown。本文仅整合本包需要的工程内容，不引入额外安装、MCP 服务和分发系统。

## 二、评测证据及局限

固定快照的 `benchmarks/cross-agent-2026-10/README.md` 报告：8 个任务、两种 Agent、有/无技能共 32 个结果；Claude 为 72/85 → 80/85，Codex 为 53/85 → 76/85。审查任务提升最明显，Codex 的 inventory 审查从 5/12 到 12/12；重构任务只有 4/12 到 6/12。

这些是上游自报结果，本次没有复跑 Agent benchmark。其限制包括：每种配置仅一次、模型 grader 的判断偏差、不同默认推理预算、技能预先显式加载，因此不能证明自动发现率，不能把单次总分作为普遍准确率。上游同时报告 Claude Bevy 功能任务 10/10 → 7/10：过度封装纯数据、系统执行顺序错误、无关格式化。部分参考修正在该轮评测之后，旧分数不能证明修订版效果。技能还增加上下文成本。

逐条 grader 有价值，例如验证 Ord/Eq/Hash 对 build metadata 的一致语义，而不只检查存在实现；但 LLM 判分仍需原始代码、工具日志与实际行为支撑。仓库热度、示例通过和模型任务分数属于不同证据。

## 三、采用与保留边界

采用：库/应用/框架上下文分类；借用修复决策顺序；Eq/Hash/Ord 一致性；panic 替代写法追踪；报告排序稳定性；按位置、触发、影响、规则和最小修复组织发现；ECS 别名、延迟命令和顺序检查；通用迁移的顺序、溢出、空值及 Unicode 边界；真正运行的 lint 正反例。

不直接采用：

- “少见输入差异只记录、等待用户提出再兼容”：与源契约保持和测试无损要求冲突，差异保持未完成，直到修复或明确批准。
- “结构不必保留”：仅适用于已授权的通用重写；Java 对象/包/文档映射继续遵守既有 migration 技能和项目规格。
- 固定数量差分输入或代码行数倍数：不能成为完成标准；按风险决定验证规模。
- 一律禁止 bool、公开字段、智能指针或框架按值参数：要有调用方和不变量证据。
- Bevy prelude wildcard 例外、函数内 enum glob 例外：不覆盖项目禁止 wildcard 的要求。
- 自动复制整套 lint、强制全 feature、格式化全库：先检查项目配置、feature 互斥和修改范围。
- 将 cargo doc 成功直接解释为所有文档门禁通过：missing-docs 和 rustdoc warning 策略需要显式配置。

## 四、实际整合方式

四个 SKILL.md 仅新增本技能内部引用，按需加载新参考资料；不跨技能使用相对文件路径。rust-by-example 的通用迁移参考通过技能名和安装命令转交 Java 正式迁移。

rust-style-clippy 新增 opt-in 的 assets/contextual-lints.toml 和 assets/clippy.toml，选取 unsafe 操作、unsafe 说明、unwrap、dbg、todo 检查，测试允许 unwrap。目标项目须增量合并配置；workspace 成员须显式继承。没有修改本包已有黄金示例的全局 lint 策略。

来源使用 MIT；四份随技能分发的参考资料各附完整 BeautifulRust 许可证和固定提交来源，保留 Morgan Linton 版权。本包原有 Apache-2.0 不替代这些第三方许可。未复制五部指南的大段摘要或引入其额外版权问题。

新增 4 个场景定义：trait identity、框架上下文、Python 可观察边界、lint 策略正反例。总场景数 97；它们是评估输入，不是已通过的 Agent 行为结果。

## 五、验证

本次新增 Clippy 策略有真实编译器正反例：反例检查 unwrap_used、dbg_macro、todo、undocumented_unsafe_blocks 的诊断代码；正例检查 Result 返回和测试断言可通过。测试通过 CI 既有 scripts/tests discovery 自动运行。

结构、lint、技能行数、链接和场景覆盖使用现有校验器。此前 30/30 黄金示例测试结果继续保留；此次没有修改这些示例的源码或 Cargo 配置，不无故重跑。上游自身包检查与测试结果、本次本包执行结果见 TRACE-REPORT.md。Agent forward-test、Bevy 实际宿主和跨平台结果未在本次验证，不声称通过。
