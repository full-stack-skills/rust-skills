<div align="center">

# rust-skills

**Validated, progressively loaded Rust Stable Agent Skills**

[![GitHub](https://img.shields.io/badge/github-full--stack--skills%2Frust--skills-green.svg)](https://github.com/full-stack-skills/rust-skills)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-purple.svg)](https://agentskills.io)

English | [简体中文](./README.zh-CN.md)

</div>

## Purpose

`rust-skills` is a Rust knowledge and engineering package for AI coding agents, not a Rust crate. Its `SKILL.md` files provide trigger metadata, task routing, workflows, validation gates, offline references, and compilable examples.

The package contains 29 skills. The `rust-stable` entry skill is currently grounded in **Rust 1.97.1**, while requiring agents to inspect the project's actual toolchain and MSRV before using version-sensitive APIs.

## Install

List the 29 available skills without installing them:

```bash
npx skills add full-stack-skills/rust-skills --list
```

Choose skills and target agents interactively for the current project:

```bash
npx skills add full-stack-skills/rust-skills
```

Install all 29 skills for all detected agents without prompts:

```bash
npx skills add full-stack-skills/rust-skills --all
```

Install one skill for the current project without prompts:

```bash
npx skills add full-stack-skills/rust-skills --skill rust-web --yes
```

Install all skills globally instead of into the current project:

```bash
npx skills add full-stack-skills/rust-skills --global --all
```

## Skill Architecture

```mermaid
flowchart TB
    S["rust-stable<br/>language semantics"]
    L["std & examples<br/>rust-stdlib / rust-by-example"]
    A["api design<br/>rust-api-design — Rust API Guidelines spine"]
    P["project engineering<br/>rust-workspace / module-layout / cargo-build /<br/>dependencies / semver / documentation / rust-java-migration"]
    D["specialized domains<br/>concurrency / unsafe-ffi / uniffi-building / macros / lombok-macros<br/>cli / web / http-client / database / web-security / embedded"]
    O["operational evidence<br/>testing / performance / observability"]
    Q["quality gates<br/>code-review / style-clippy"]

    S --> L
    S --> A
    L --> A
    S --> P
    A --> P
    A --> Q
    P --> D
    D --> O
    O --> Q
```

| Layer | Skill | Responsibility |
|---|---|---|
| Core | `rust-stable` | Ownership, borrowing, lifetimes, traits, generics, pattern matching, closures, error propagation |
| Core | `rust-stdlib` | Std API selection — collections, smart pointers, string types, interior mutability, I/O, iterators, channels, time, path, process |
| Core | `rust-by-example` | Concrete code patterns — type conversions, flow control, closures, modules, generics, traits, errors, attributes, unsafe, migrations |
| Design | `rust-api-design` | Rust API Guidelines (~100 C-* rules): naming, interop traits, type safety, future-proofing |
| Design | `rust-crate-discovery` | Search crates.io, evaluate across 4 sources (crates.io/docs.rs/GitHub/RustSec), weighted 0-100 score, red-flag detection, comparison |
| Engineering | `rust-workspace` | Project-driven crate boundaries and small root-flat, growing hybrid, or large contained/grouped workspaces, plus dependency DAGs and `[workspace.*]` configuration |
| Engineering | `rust-module-layout` | In-crate `src/` directory tree, `lib.rs` facade, `mod` declarations, visibility, re-exports — the companion to `rust-workspace` |
| Engineering | `rust-cargo-build` | Manifests, dependencies, features, resolver, profiles, build scripts, `.cargo/config.toml`, Cargo Home, source replacement |
| Engineering | `rust-dependencies` | Version requirement syntax, supply-chain governance (cargo-deny, cargo-audit), private registries, vendoring |
| Engineering | `rust-semver` | Breaking-change classification, `cargo-semver-checks`, workspace publishing, yank/advisory workflows |
| Engineering | `rust-documentation` | Rustdoc API contracts, doctests, API Guidelines Documentation chapter, mdBook guides and release gates |
| Engineering | `rust-java-migration` | Rust adapter of the shared Java migration profile: derive target crate/workspace topology, preserve the full object/contract inventory, `<project>-test`, source tests/assets, differential parity, host integration, and rollback |
| Engineering | `rust-java-migration-testing` | Rust testing adapter: place `<project>-test` by the recorded topology, preserve every source case and asset, require full Java/Rust differential MATCH, then add Rust obligations |
| Domain | `rust-concurrency` | Threads, async runtimes, CPU parallelism, synchronization, backpressure, supervision and model testing |
| Domain | `rust-testing` | Unit, integration and doc tests, benchmarks and coverage |
| Domain | `rust-performance` | Measurement plans, Criterion benchmarks, CPU/latency/memory profiling and regression proof |
| Domain | `rust-observability` | Structured tracing, metrics, OpenTelemetry context and runtime diagnostics |
| Domain | `rust-unsafe-ffi` | Unsafe, raw pointers, layout, FFI and Miri |
| Domain | `rust-uniffi-building` | UniFFI interface modeling, scaffolding, binding generation, Kotlin/Swift/Python/Ruby/WASM integration, packaging, and cross-language tests |
| Domain | `rust-macros` | Declarative and procedural macros |
| Domain | `rust-lombok-macros` | Controlled `lombok-macros` accessors, constructors and debug formatting |
| Domain | `rust-cli` | End-to-end CLI contracts, standard streams, exit codes and process tests |
| Domain | `rust-web` | Server-side HTTP APIs, handler boundaries, middleware and lifecycle |
| Domain | `rust-http-client` | Reusable outbound HTTP clients, transport policy, bounded responses, retries and test servers |
| Domain | `rust-database` | SQL/ORM, schema migrations, transactions, pools and real database verification |
| Domain | `rust-web-security` | Threat modeling, authentication, authorization, sessions, tokens and browser security |
| Domain | `rust-embedded` | Bare-metal firmware, portable no_std drivers and hardware validation |
| Quality | `rust-code-review` | Correctness, safety, performance, APIs and dependencies — with Rust API Guidelines review lens |
| Quality | `rust-style-clippy` | rustfmt, Clippy, Edition migration, diagnostics, and API Guidelines ↔ Clippy lint mapping |

## Repository Layout

```text
rust-skills/
├── .claude-plugin/plugin.json
├── .github/workflows/quality.yml
├── scripts/validate_skills.py
├── skills/
│   └── <skill-name>/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       ├── references/
│       └── examples/
├── TRACE-REPORT.md
└── LICENSE
```

## Quality Gates

```bash
python3 scripts/validate_skills.py
python3 scripts/validate_skills.py --check-examples
# Fetch all locked dependencies first on a fresh machine or CI:
python3 scripts/validate_skills.py --check-examples --fetch-dependencies
python3 -m unittest discover -s scripts/tests -v
python3 -m unittest discover -s skills/rust-java-migration/scripts/tests -v
python3 -m unittest discover -s skills/rust-java-migration-testing/scripts/tests -v
```

Validation covers manifest/directory parity, frontmatter, the 500-line limit, relative Markdown links, code fences, Codex UI metadata, and compilable golden examples.

Validation has three separate layers: structural checks (including optional `license` metadata and locked examples), executable golden tests, and Agent forward-tests. The example gate also builds the UniFFI native library, generates Python bindings, and executes Python assertions against it. `evaluation/scenarios.json` contains 97 scenario definitions covering 29 skills; structural coverage does not mean an Agent has passed them. See [TRACE-REPORT.md](TRACE-REPORT.md) for the current evidence and limitations.

## BeautifulRust integration

The 29-skill package incorporates context-sensitive ownership, evidence-led review, behavior-preserving ports and tested opt-in lint policies. See [analysis, provenance and verification](docs/research/2026-11-04-beautifulrust-integration.md). Original migration contracts remain authoritative; third-party MIT notices ship with the adapted references.

## v3.9 Java-to-Rust Migration Testing and Component Catalog

- Renames the migration test skill to `rust-java-migration-testing` and makes its trigger reflect source-test alignment, Rust-specific obligations, and valuable coverage growth.
- Adds a three-ledger SOP (`SOURCE_PARITY`, `RUST_OBLIGATION`, `VALUE_ADD`), a Java/Rust test inventory script, a migration-test ledger template, and a manual test-value rubric.
- Extracts positive shared-conformance and exact-assertion patterns plus ignored-result, parse-only, generic-error, unobserved-cache, and coverage-burst counterexamples from the Vernal Framework port.
- Converts collected Rust component notes into a provenance-aware candidate catalog. Candidate discovery, manifest declaration, contract evidence, real-host verification, and production readiness remain separate states.
- Adds an executable crates.io discovery and evaluation SOP for unmapped Java dependencies: capability/protocol query families, hard gates, separate contract-fitness and ecosystem-health evidence, contextual usage/activity interpretation, resolved-graph review, and risk-focused candidate spikes.
- Upgrades all four migration templates with separate Java/Rust baselines, last-audited dates, evidence anchors, cross-document consistency checks, component research status, and the three test ledgers.

## v3.8 Java-to-Rust Decision and Verification SOP

- Extends `rust-java-migration` with contract-led component selection, hard filters, high-risk POCs, explicit adoption states, shared adapter conformance, and rollback/exit decisions.
- Adds the migration verification foundation, separating mirrored Java contracts from golden/live differential evidence and real-host/non-functional acceptance.
- Upgrades all four migration document templates with component ownership, evidence levels, lifecycle/cancellation/error-surface matrices, and honest completion accounting.
- Adds a heuristic test-review script that never auto-deletes tests, a mutation-test wrapper, and a dependency-free golden example for redacted public errors with preserved source chains.

## v3.7 UniFFI Multi-Language Bindings

- Adds `rust-uniffi-building` for exposing Rust libraries to Kotlin/Android, Swift/Apple platforms, Python, Ruby, and experimental WASM through Mozilla UniFFI.
- Covers procedural-macro versus UDL selection, records/enums/errors/objects/traits/callbacks/custom types, scaffolding, `uniffi.toml`, library-mode generation, async cancellation, host integration, packaging, and upgrades.
- Maps all 68 pages in the official UniFFI guide into progressively loaded references rather than copying the full guide into `SKILL.md`.
- Ships a version-locked UniFFI 0.32.0 golden library and local bindgen CLI; validation compiles the Rust API and generates real Python bindings from the built dynamic library.

## v3.6 Java-to-Rust Migration

- Adds `rust-java-migration`, an evidence-driven workflow for repeatable Maven/Gradle-to-Cargo migrations and incomplete-port audits.
- Ships four Chinese per-module document templates: migration roadmap, object mapping, semantic mapping, and object/name consistency audit.
- Adds deterministic scripts to scaffold those documents and flag structural red lines such as migration objects in facade files, wildcard imports, and unapproved `todo!()`/`unimplemented!()` bodies.
- Separates structural registration, real implementation, behavioral parity, real-host integration, and production readiness so placeholder modules and API manifests cannot inflate completion claims.
- Covers CodeGraph-guided call-chain comparison, overload mapping, annotation-to-macro boundaries, differential tests, real script replay, concurrency acceptance, load/soak tests, fuzzing, host integration, and gray rollback drills.

## v3.5 Crate Discovery and Evaluation

- Adds `rust-crate-discovery` for the **pre-adoption discovery + evaluation phase** — search crates.io, fetch metadata from 4 sources (crates.io API, docs.rs, GitHub API, RustSec advisory DB), apply a weighted 0-100 scoring model across adoption (30) / maintenance (25) / documentation (15) / maturity (15) / community (10) / license (5), flag red concerns (advisories, stale, no docs, single-maintainer bus factor), and recommend the best fit. Ships with a stdlib-only `scripts/crate_eval.py` supporting `search`, `eval`, and `compare` subcommands with human-readable and JSON output. Complements `rust-dependencies` (post-adoption governance) and `rust-semver` (version policy).

## v3.4 Standard Library and Example-Driven Patterns

- Adds `rust-stdlib` for std API selection — collections (HashMap/BTreeMap/Vec/VecDeque/LinkedList/BinaryHeap), smart pointers (Box/Rc/Arc/RefCell/Mutex/OnceLock/LazyLock), string types (String/&str/OsString/PathBuf/Cow), interior mutability (Cell/RefCell/OnceCell), I/O streams, iterators, Option/Result combinators, threads and mpsc channels, time, path, process. Includes 10 reference files and a `golden-stdlib` crate with 10 tests exercising each topic.
- Adds `rust-by-example` for concrete code patterns — type conversions, flow control, closures, modules, generics, traits, error handling, attributes, unsafe, procedural macros overview, inline assembly, and a cross-language migration table (Java/Python/Go/C++/JS). Includes 11 reference files and a `golden-by-example` crate with 10 tests.
- Slims `rust-stable` to focus on **language semantics** (ownership, lifetimes, traits, generics, pattern matching, closures, Edition differences). Routes std API questions to `rust-stdlib` and "how do I write X" questions to `rust-by-example`.
- Deepens `rust-style-clippy` with all 10 lint groups (including `cargo`, `suspicious`, `nursery`), `#[expect]` attribute (Rust 1.81+), lint `priority` layering, full `clippy.toml` reference, and ready-to-paste production CI policies by project type (library / application / embedded). Adds `references/clippy-lint-policy.md`.
- Deepens `rust-api-design` Type Safety chapter from 3 to 9 rules: adds C-SIGNED, C-BITFLAG, C-WRAPPER, C-INTERVAL, C-COMMENT-HIDDEN with code examples.
- Adds Cargo Guide onboarding to `rust-cargo-build` — cargo new/init, everyday command loop, dependencies, package layout, Cargo.toml vs Cargo.lock policy, and CI templates (GitHub Actions + GitLab CI). Adds `references/cargo-guide-workflow.md`.

## v3.3 API Design and Supply-Chain Coverage

- Adds `rust-api-design` as the spine skill covering the [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/) — ~100 C-* rules across naming, interop, type safety, predictability, flexibility, dependability, debuggability, and future-proofing. Comes with a compiled `golden-api` crate demonstrating every rule.
- Adds `rust-dependencies` for dependency governance at scale — version requirement syntax, sources (crates.io / git / path / private registry / vendor), `cargo-deny` (4 tables), `cargo-audit`, `cargo-outdated`, Renovate/Dependabot automation, and supply-chain policy.
- Adds `rust-semver` for breaking-change classification, `cargo-semver-checks`, workspace lockstep publishing via `cargo-workspaces`, yank/deprecate workflows, and RustSec advisory response.
- Enriches `rust-documentation` with the API Guidelines Documentation chapter (C-DOC, C-DOC-COMMENT, C-META, C-EXAMPLE, C-LINK) and a new `references/api-guidelines-documentation.md`.
- Enriches `rust-cargo-build` with Cargo Book Reference depth — `.cargo/config.toml` sections, `[lints]` table, Cargo Home, source replacement, `cargo metadata` scripting, and a new `references/cargo-reference-cheatsheet.md`.
- Enriches `rust-code-review` with the API Guidelines review lens (Dependability, Type safety, Interoperability, Future-proofing) and a new `references/api-guidelines-checklist.md`.
- Enriches `rust-style-clippy` with the API Guidelines ↔ Clippy lint mapping (12 high-value mappings in SKILL.md, 25+ in `references/api-guidelines-to-clippy.md`).

## v3.0 Engineering Tooling

- Adds `rust-documentation` for rustdoc contracts, doctests, mdBook guides, link checking, and documentation release quality.
- Adds `rust-http-client` for reusable clients, TLS/proxy/redirect policy, timeouts, bounded bodies, retry safety, and deterministic local-server tests.
- Adds `rust-observability` for `tracing`, bounded-cardinality metrics, OpenTelemetry context propagation, and runtime diagnostics.
- Adds `rust-performance` for hypothesis-driven benchmarks, CPU/latency/memory/size/compile-time profiling, and regression evidence.
- Expands `rust-concurrency` with Tokio-versus-Rayon selection, Crossbeam and concurrent-state tools, bounded backpressure, task supervision, Loom model tests, and runtime diagnostics.
- Records the next-stage RPC, messaging, data-format, WebAssembly, and lower-level networking decisions in [PHASE-2-EVALUATION.md](PHASE-2-EVALUATION.md).

## v2.3 Lombok Macros

- Adds `rust-lombok-macros` as an independent skill for the locked `lombok-macros` API, rather than overloading general procedural-macro authoring.
- Covers minimal derive selection, accessor ownership and visibility, setter conversions, constructor defaults, Debug redaction, MSRV verification, and generated-API contract tests.
- Explicitly blocks generated setters, mutable getters, constructors, and Debug-backed Display when they would bypass domain invariants, panic on optional/error data, or expose secrets and unstable user output.

## v2.2 Engineering Hardening

- Extracts actor, bounded-queue, backpressure, slow-consumer, task-supervision, single-worker runtime, and graceful-shutdown patterns from the rmux production case study into `rust-concurrency`.
- Adds third-party dependency selection, feature/platform isolation, version constraints, `cargo-deny`, and security-exception governance to `rust-cargo-build`.
- Adds on-demand references for workspace boundaries, daemon/IPC/PTY/TUI design, concurrency/platform testing, production Rust idioms, and cryptographic dependency boundaries.
- rmux remains case-study evidence only; the skills do not depend on its source or treat its constants, crate versions, or cryptographic protocol as universal defaults.

## v2.1 Additions

- `rust-database` owns data access stacks, schema migrations, transactions, connection pools, and real-database verification.
- `rust-web-security` owns web threat modeling, authentication, object/tenant authorization, sessions/tokens, CSRF/CORS, SSRF, and security auditing.

## v2.0 Migration

`rust-1.97` has been replaced by `rust-stable`. The old name represented a fixed historical snapshot while claiming to be current. Update explicit invocations to `$rust-stable`.

## Authoritative Sources

- [rust-lang/rust source](https://github.com/rust-lang/rust)
- [Rust Release Notes](https://doc.rust-lang.org/stable/releases.html)
- [The Rust Programming Language](https://doc.rust-lang.org/book/)
- [Rust Standard Library](https://doc.rust-lang.org/std/)
- [Rust Reference](https://doc.rust-lang.org/reference/)
- [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/) — the de-facto standard checklist for crate API design
- [Cargo Book](https://doc.rust-lang.org/cargo/)
- [Cargo Semver Reference](https://doc.rust-lang.org/cargo/reference/semver.html)
- [cargo-semver-checks](https://github.com/obi1kenobi/cargo-semver-checks)
- [cargo-deny](https://embarkstudios.github.io/cargo-deny/)
- [RustSec Advisory Database](https://rustsec.org/)
- [Rust Edition Guide](https://doc.rust-lang.org/edition-guide/)
- [Rustonomicon](https://doc.rust-lang.org/nomicon/)
- [UniFFI User Guide](https://mozilla.github.io/uniffi-rs/latest/) and [mozilla/uniffi-rs](https://github.com/mozilla/uniffi-rs)
- [lombok-macros on crates.io](https://crates.io/crates/lombok-macros) and [versioned docs.rs API](https://docs.rs/lombok-macros/2.0.32/lombok_macros/)
- [Rustdoc](https://doc.rust-lang.org/rustdoc/), [mdBook](https://rust-lang.github.io/mdBook/), [Tokio](https://tokio.rs/), and [Rayon](https://docs.rs/rayon/)
- [reqwest](https://docs.rs/reqwest/), [Tower](https://docs.rs/tower/), [tracing](https://docs.rs/tracing/), and [OpenTelemetry Rust](https://opentelemetry.io/docs/languages/rust/)
- [Criterion.rs](https://bheisler.github.io/criterion.rs/book/), [cargo-flamegraph](https://github.com/flamegraph-rs/flamegraph), [Samply](https://github.com/mstange/samply), [clap](https://docs.rs/clap/), [cargo-deny](https://embarkstudios.github.io/cargo-deny/), and [cargo-nextest](https://nexte.st/)
- [SQLx](https://docs.rs/sqlx/), [Diesel](https://diesel.rs/guides/), and [SeaORM](https://www.sea-ql.org/SeaORM/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) and [RFC 8725](https://datatracker.ietf.org/doc/html/rfc8725)

## License

Apache License 2.0. See [LICENSE](LICENSE).
