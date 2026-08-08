#!/usr/bin/env python3
"""Fail closed when the public research template gains runtime authority."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> None:
    print(f"boundary check failed: {message}", file=sys.stderr)
    raise SystemExit(1)


root_manifest = (ROOT / "Cargo.toml").read_text(encoding="utf-8")
expected_member = 'members = ["crates/okx-derivatives-research-boundary"]'
if expected_member not in root_manifest:
    fail("workspace members changed")

workflow_directory = ROOT / ".github/workflows"
if workflow_directory.exists() and any(workflow_directory.iterdir()):
    fail("GitHub Actions workflows are prohibited")

for manifest_path in ROOT.rglob("Cargo.toml"):
    if manifest_path.parent == ROOT:
        continue
    manifest = manifest_path.read_text(encoding="utf-8")
    dependency_section = re.search(
        r"(?m)^\s*\[(?:target\..+\.)?(?:dev-|build-)?dependencies\]\s*$",
        manifest,
    )
    if dependency_section:
        fail(f"dependency section in {manifest_path.relative_to(ROOT)}")

for secret_name in (".env", "id_rsa", "id_ed25519"):
    if any(path.is_file() for path in ROOT.rglob(secret_name)):
        fail(f"prohibited secret-shaped file: {secret_name}")

crate_roots = list(ROOT.glob("crates/*/src/lib.rs")) + list(ROOT.glob("crates/*/src/main.rs"))
if not crate_roots:
    fail("no Rust crate root found")
for crate_root in crate_roots:
    if "#![forbid(unsafe_code)]" not in crate_root.read_text(encoding="utf-8"):
        fail(f"unsafe code is not forbidden in {crate_root.relative_to(ROOT)}")

source = "\n".join(
    path.read_text(encoding="utf-8")
    for path in ROOT.glob("crates/*/src/**/*.rs")
)
prohibited = (
    "/api/v5/account/",
    "/api/v5/trade/",
    "/ws/v5/private",
    "place_order",
    "amend_order",
    "cancel_order",
    "set_leverage",
    "transfer_collateral",
    "connect_async",
)
for token in prohibited:
    if token in source:
        fail(f"prohibited runtime token in Rust source: {token}")

required_docs = {
    "README.md": ("Official OKX archives", "Confirmation remains unopened"),
    "docs/data-governance.md": ("create-new", "explicitly unobservable"),
}
for relative, phrases in required_docs.items():
    contents = (ROOT / relative).read_text(encoding="utf-8")
    for phrase in phrases:
        if phrase not in contents:
            fail(f"{relative} is missing boundary phrase {phrase!r}")

print("derivatives research boundary checks passed")
