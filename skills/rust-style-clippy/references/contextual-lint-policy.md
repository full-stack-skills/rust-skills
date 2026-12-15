# Contextual lint policy

Inspired by [BeautifulRust](https://github.com/morganlinton/BeautifulRust/tree/edd3e86087eda07983251056508fe3b8856d85d7/lints), MIT, Copyright (c) 2026 Morgan Linton. See [license](beautifulrust-license.txt).

The bundled `assets/contextual-lints.toml` is a small opt-in policy for external-input and unsafe risks. Merge its tables into existing Cargo configuration; never replace a project's policy. A workspace root uses `[workspace.lints.*]`, and each member must opt in through `[lints] workspace = true`. Put `assets/clippy.toml` beside the target Cargo.toml. Check MSRV before using `#[expect]` (Rust 1.81+) and reason-bearing suppressions.

Keep warning denial in CI rather than adding `#![deny(warnings)]` to reusable source. Prefer a narrow, justified `#[expect]` where supported; do not force it onto an older MSRV. An expectation becoming unfulfilled is a diagnostic, not an unconditional error without a configured warning gate.

Do not enable every restriction lint, forbid every boolean setter, hide all passive-data fields, ban all smart pointers in signatures, or mechanically change framework callbacks. Library documentation, application output, test assertions, framework query complexity and generated bindings need different policies. `cargo doc --no-deps` alone does not enable missing-doc or broken-link denial: choose rustdoc lints and `RUSTDOCFLAGS` explicitly when those are required gates.

The policy's unsafe, unwrap, debug and placeholder checks are exercised by real positive/negative Clippy fixtures in `scripts/tests/test_contextual_lints.py`; lint success does not prove runtime semantics. Compile with the project's supported feature sets; `--all-features` is inappropriate when features are mutually exclusive.
