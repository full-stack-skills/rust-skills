# rust-skills 技能维护指南

## 1. 职责与边界

本库维护 Rust 工程、库开发、互操作和 Java 迁移。按实际工具链、crate、feature 与源码示例验证。迁移保持所有权、错误、并发和序列化约定。

## 2. 技能命名

- 统一采用小写 ASCII 字母、数字和单个短横线，长度为 1–64 个字符。首尾用字母或数字，禁止连续短横线、宿主前缀和重复的技术前缀。
- 按语言、框架、产品或领域确定一个范围，再写技术或任务。仅在版本影响选用时单独分词，产品固有数字保留。组件用法省略 `-use`，能力用具体动作或职责表达，`patterns` 只用于模式。
- 使用 `rust-<技术或职责>`，Java 迁入用 `rust-java-migration[-testing]`。
- 本库示例为 `rust-cargo-build`、`rust-java-migration-testing`。

## 3. 目录与事实来源

以 `skills/<name>/SKILL.md` 为入口，目录名与 YAML 的 `name` 完全一致。根目录 `README.md` 与 `README.zh-CN.md` 描述对外用法。公开入口变更沿用 `openspec/`，先查现有规格和在途变更。

## 4. 内容与引用

- `description` 用一行说明适用任务和触发条件。入口少于 500 行，更严格的库内要求优先。长资料、示例和脚本分别放在本技能的 `references/`、`examples/`、`scripts/`。保留来源和许可。
- 技能应能单独安装。内部资源可用相对路径，跨技能禁止引用兄弟目录。挂载脚本按 `/mnt/skills/user/<name>/scripts/` 引用。需要交给本库其他技能时，写出真实标识和对应安装命令，例如 `npx skills add full-stack-skills/rust-skills --skill rust-cargo-build`。

## 5. 新增、改名与兼容

- 先对照本库及同一集合的技能名和触发场景，避免同名或重复职责。改名记录旧名到新名的映射，移动原目录并修改声明。
- 同步 `.claude-plugin/plugin.json` 中的技能路径，并更新现有索引、`agents/openai.yaml` 的显式调用、示例、脚本路径、测试及跨库引用。保留真实依赖名、命令、配置键、上游链接和历史归档。

## 6. 验证与交付

在库根目录运行 `python3 scripts/lint_skills.py`、`python3 scripts/validate_skills.py`。核对名称唯一性、目录与声明、登记范围和引用，再验证受影响的示例。交付时列出名称变化、已做的验证和需下游迁移的调用。安装、提交与发布按授权执行。
