# Behavior-preserving ports into Rust

Adapted from [BeautifulRust rust-port](https://github.com/morganlinton/BeautifulRust/tree/edd3e86087eda07983251056508fe3b8856d85d7/skills/rust-port), MIT, Copyright (c) 2026 Morgan Linton. See [license](beautifulrust-license.txt). This is general C/C++/Python/Go/JavaScript/TypeScript guidance; it does not replace a project's migration specification.

## Freeze the contract, then port tests

Inventory public operations, concrete source cases, errors, side effects, ordering and ties, empty input, numeric boundaries, whitespace, encoding and cleanup. Preserve known quirks unless a behavior change is authorized. Run original tests when executable; otherwise distinguish characterization inferred from source from measured differential results.

Translate source tests before implementation where practical; retain stable mappings to each concrete case and original assertion. Add target-specific safety tests separately. Compare identical inputs against the pinned source executable or pinned golden outputs. A passing Rust-only test proves local behavior, not source parity.

## Language fault lines

| Source behavior | Rust decision and verification |
|---|---|
| C pointer/length, sentinel/error code, errno | Owned buffers/slices, Option and typed Result; distinguish invalid input, absence and I/O failure; preserve observable limits and error detail |
| C locale parsing, buffer truncation | Check locale, accepted grammar, overflow and truncation before replacing with Rust parsing; no automatic equivalence |
| Python insertion-ordered dict, stable ties | Use an ordered representation when order is observable; do not substitute unordered HashMap output |
| Python arbitrary integers, splitlines/strip/Unicode predicates | Select integer range and overflow policy explicitly; compare CRLF, Unicode separators, whitespace and empty records against the source |
| Go nil/interface and concurrent channels | Model absent, typed value and error separately; verify channel closure, blocking and cancellation semantics |
| JavaScript null versus undefined, numbers | Preserve the distinction if observable; check integer precision, NaN, signed zero and coercion contracts before selecting Option or numeric types |

Use Rust-native ownership and errors, but preserve required behavior. Do not silently classify uncommon inputs as out of scope. Document a discovered difference as an unresolved gap until approved or fixed. Use compatibility shims only for actual contractual differences; avoid rebuilding a source runtime without evidence.

## Keep delivery proportionate

Keep the source algorithm unless a change is justified and authorized. Add only APIs callers need. Line-count ratios are investigation hints, never acceptance thresholds. A short port may use a compact API/test mapping and differences note; an existing formal migration keeps its authoritative documents. Java migrations hand off to **`rust-java-migration`**. Install: `npx skills add full-stack-skills/rust-skills --skill rust-java-migration`.

Use risk-focused differential cases, property tests or fuzzing according to the parser/protocol/safety boundary; do not use a fixed sample count to declare equivalence.
