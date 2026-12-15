# Ownership decisions in context

Inspired by [BeautifulRust rust-best-practices](https://github.com/morganlinton/BeautifulRust/tree/edd3e86087eda07983251056508fe3b8856d85d7/skills/rust-best-practices), MIT, Copyright (c) 2026 Morgan Linton. See [license](beautifulrust-license.txt).

Before adding a clone to fix a borrow error, check whether it changes identity or loses later mutations. First bind a temporary or shorten a borrow; then separate typed intermediate expressions, use `Option::take`, `mem::take` or `mem::replace` for owned fields, or borrow disjoint fields directly. Shared ownership is appropriate when the lifecycle requires it; it should not be introduced merely to hide an unclear boundary. Clone immutable values deliberately when copying is the intended contract.

A reusable public library needs deliberate ownership, documented errors and stable API types. A private application often benefits from concrete arguments and simple owned results. Do not generalize a private helper solely to imitate library guidance. Conversely, a monomorphization-cost argument alone does not justify breaking a supported generic API.

Choose parameters from what the function does: borrow read-only data, borrow mutably for in-place updates, consume values it stores or transfers. Prefer `&str` and slices when only reading, but preserve caller-buffer reuse APIs and explicit ownership/FFI contracts. Arc-backed service handles, borrowed views and allocation-free lifetimes are legitimate designs when their contracts need them.

Classify errors by caller action rather than appearance. Library errors should preserve structured context and causes; applications may add presentation context. Never replace a panic with a different panic spelling, discard the source error for a neat enum, or print secrets while adding context.
