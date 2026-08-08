# OKX derivatives research template

`okx-derivatives-research-template` is a minimal, fail-closed starting point for deterministic, credential-free studies of public OKX derivatives data. It makes research authority and data-governance constraints executable before strategies, simulations, or acquisition code are added.

This repository contains no trading runtime, authenticated endpoint, private WebSocket, account state, order capability, leverage or margin mutation, persistent market-data collector, strategy, or research result.

## Contents

- `okx-derivatives-research-boundary` exposes compile-time declarations that keep the workspace research-only and without trading or collector authority.
- `docs/data-governance.md` defines external, create-new data and manifest handling.
- `docs/research-methodology.md` defines preregistration and sealed confirmation-period expectations.
- `scripts/check_boundaries.py` rejects dependencies, unsafe crate roots, secret-shaped files, trading endpoints, order operations, and private-stream authority.

Official OKX archives and credential-free public metadata are the default sources. Raw data, generated datasets, experiment outputs, and governance manifests stay outside Git. A missing field or archive period fails readiness; it does not authorize synthetic replacement or an unreviewed live collector.

## Validation

Rust 1.96.0 is selected by `rust-toolchain.toml`.

```bash
python3 scripts/check_boundaries.py
cargo fmt --all --check
cargo check --locked --workspace --all-targets
cargo clippy --locked --workspace --all-targets -- -D warnings
cargo test --locked --workspace
cargo build --locked --release --workspace
```

## Starting a study

Before opening data, define the exact product and instrument, permitted official sources, parser revision, discovery and confirmation periods, signals, parameters, costs, stress cases, and allowed outcomes. Discovery and confirmation periods must not overlap. Confirmation remains unopened during discovery.

Evaluation should be deterministic, chronological, account-free, and explicit about properties that archives cannot observe. Use exact decimal arithmetic for economic values. Research results cannot authorize trading or account changes; any operational implementation requires an independent safety review.

This template is not financial advice. Derivatives are high-risk instruments, and research results may be incomplete, incorrect, or non-reproducible.

## License

Licensed under the [MIT License](LICENSE). Copyright (c) 2026 `silarin`.

See [SECURITY.md](SECURITY.md) for credential and vulnerability reporting guidance.
