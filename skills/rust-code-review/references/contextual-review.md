# Contextual, evidence-led Rust review

Adapted from [BeautifulRust rust-review](https://github.com/morganlinton/BeautifulRust/tree/edd3e86087eda07983251056508fe3b8856d85d7/skills/rust-review), MIT, Copyright (c) 2026 Morgan Linton. See [license](beautifulrust-license.txt).

## Establish context before applying a rule

Classify the touched boundary as a reusable library, private application, or framework callback. A `lib.rs` alone does not establish that an API is externally supported. Read callers and the compatibility contract. For a diff, limit findings to changed behavior and consequences in callers. Review-only authorization does not authorize rewriting code or formatting unrelated files.

## Rules that need semantic proof

- Check `Eq`, `Hash`, `PartialOrd`, and `Ord` together. If ordering ignores metadata, equality and hashing must use the same identity. Use equal-but-differently-annotated values as a regression input; check both ordered and hash collections.
- Trace a public parse or I/O input to panic sites, including `unwrap_or_else` closures, indexing and overflowing arithmetic. A different spelling of panic is still a reachable failure.
- Distinguish an intentional `Arc<T>` API or FFI-owned object from accidental ownership leakage. Do not remove a pointer type without checking its lifecycle contract.
- For observable reports, preserve deterministic ordering; `HashMap` order is not a stable user contract.
- In ECS/framework code, validate query aliasing, same-frame producer/consumer ordering, deferred mutation visibility, and absent/duplicate entity behavior. Framework wrappers passed by value may already represent borrows. Plain-data public fields do not automatically require getters. Check the locked framework version and project import policy; framework conventions do not override a project's no-glob rule.

## Finding contract

Every actionable finding needs a tight current location, a triggering input/caller, a consequence, a named guideline or lint where applicable, and the smallest useful correction or regression test. A guideline name helps explain the finding; violating an opinion alone does not establish a defect.

Prioritize correctness, safety, external-input panic and compatibility defects; then error/context and test gaps; then optional polish. Group repeated instances. Do not manufacture a quota of findings. Record deliberate trade-offs without treating them as bugs. After findings, briefly identify useful contracts to preserve and commands actually run. Never require a patch when the host's review format only accepts a concise comment.
