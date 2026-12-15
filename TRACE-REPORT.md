# rust-skills 评测与验证基线

更新日期：2026-11-04。插件版本：3.9.0。

## 当前范围与事实源

- 插件清单和 `skills/`：29 个技能，29 份 `agents/openai.yaml`。
- 校验器直接发现的 `examples/golden-*/Cargo.toml`：30 个；嵌套成员由对应 workspace 命令验证。
- `evaluation/scenarios.json`：97 个场景，覆盖全部 29 个技能，每个技能至少被两个场景引用。
- `rust-stable/references/release-current.md` 中的 Rust 1.97.1 是 2026-07-20 的历史知识快照，不代表自动追踪的最新 stable。
- CI 的工具链基线仍为 1.97.1；本次本地工具链为 Rust/Cargo 1.98.1（macOS ARM64）。本地结果不能替代该 CI 工具链或其他目标平台结果。

## 可重复门禁

```bash
python3 scripts/lint_skills.py
python3 scripts/validate_skills.py
python3 -m unittest discover -s scripts/tests -v
python3 -m unittest discover -s skills/rust-java-migration/scripts/tests -v
python3 -m unittest discover -s skills/rust-java-migration-testing/scripts/tests -v
python3 scripts/validate_skills.py --check-examples --fetch-dependencies
```

结构检查覆盖清单与目录一致性、名称与描述、可选 `license` 字段、500 行上限、代理元数据、Markdown 链接和围栏、示例与锁文件，以及场景结构和技能覆盖。未知 frontmatter 字段仍然报错。

示例门禁把源码复制到临时目录，预取每个示例的锁定依赖，然后离线执行 fmt、check、test、Clippy。省略 `--fetch-dependencies` 时只使用已有缓存；缺依赖会失败，不会跳过示例。构建、测试和 Clippy 使用 `--locked`，防止无声更新依赖。锁文件随示例发布。

UniFFI 示例额外构建本机动态库，通过本地 bindgen CLI 生成 Python 绑定，再由真实 Python 进程导入模块，断言字符串规范化和对象方法返回值。此结果只证明本机 Python 绑定边界，不证明 Kotlin、Swift、Ruby、WASM 或目标设备集成。

## 本次验证结果

- skill-lint：29 个技能，0 错误。
- 结构校验：29 个技能、30 个示例及本地 Markdown 链接通过。
- 校验器与 lint 策略回归：6 项通过；修复前许可证兼容测试失败，依赖预取与绑定执行测试因功能缺失报错。
- 迁移布局与文档生成回归：9 项通过。
- 迁移测试审计回归：11 项通过。
- 黄金示例：30/30 通过 fmt、check、test、Clippy；UniFFI 另通过动态库构建、Python 绑定生成与真实调用。首轮 24 项通过，5 项因锁文件在启动后才补齐而失败，HTTP 示例因冗余导入失败；补齐锁文件、删除冗余导入后，对这 6 项完整重跑全部门禁并通过。其余已通过示例源码未变化。
- 远端 CI：本次未触发、未查询；修改尚未提交推送。

## Agent forward-test 边界

场景定义和覆盖关系通过结构检查，不能据此声明 Agent 触发准确率、交接正确性或任务成功率。本次未执行独立 Agent forward-test，不提供虚构的 TRACE 综合分。

执行 forward-test 时，对每个 case 使用新上下文，只提供用户 prompt 和已安装技能，不提供期望技能或 assertions；记录实际加载技能、输出、命令和测试结果，再逐条评判 assertions。只有原始结果满足断言才判为通过。技能修改后运行受影响场景；发布评估应覆盖全部场景。

## 历史记录与维护

原 2026-07-20 报告属于 3.0.0、19 个技能和 44 个场景的历史基线，不能作为当前版本通过证明；详细历史保留在 Git 中。`PHASE-2-EVALUATION.md` 是同日候选技能评估，不表示其中候选已实现。

维护时同步技能清单、示例锁文件、场景、README 和本报告；版本敏感知识更新须检查目标项目实际工具链和 MSRV，重新运行受影响示例，不把历史版本号改称当前最新版本。Agent 场景评估与本地示例验证分别记录。

## BeautifulRust 增量整合（2026-11-04）

固定读取上游 `edd3e86087eda07983251056508fe3b8856d85d7`，四个既有技能新增按需参考，技能数仍为 29，新增四个场景后共 97。详见 [分析与整合报告](docs/research/2026-11-04-beautifulrust-integration.md)。

- 本包 scripts/tests：6/6 通过，含真实 Clippy 正反例；不是仅断言配置文本存在。
- 本包结构与 skill-lint：通过，新增资料链接有效，全部技能仍符合 500 行门禁。
- 上游临时快照：55 项 Python 测试通过，check-skill 为 0 errors / 0 warnings。没有执行其完整示例、全 lint 或 Agent benchmark。
- 此次未更改本包黄金示例源码，沿用上节实际验证；新配置采用单独编译测试。
- 新增场景未执行独立 Agent forward-test，不将上游结果转写为本包通过率。
