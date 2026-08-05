#!/usr/bin/env python3
"""Hash an explicitly declared OKF Concept set for an anti-slop-writing run.

The receipt proves the declared Concept IDs and exact file bytes. It does not
prove that the files were read or that the model applied the Concepts; run-trace
read events, task bindings, and verification provide separate evidence.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath


RESERVED = {"index.md", "log.md"}


def normalize_concept_id(raw: str) -> str:
    candidate = raw.strip().strip("`").replace("\\", "/").lstrip("/")
    if candidate.endswith(".md"):
        candidate = candidate[:-3]
    path = PurePosixPath(candidate)
    if not candidate or path.is_absolute() or ".." in path.parts:
        raise ValueError(f"invalid Concept ID: {raw}")
    if f"{path.name}.md" in RESERVED:
        raise ValueError(f"reserved file is not a Concept: {raw}")
    return path.as_posix()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build_receipt(bundle_root: Path, raw_ids: list[str]) -> dict[str, object]:
    root = bundle_root.resolve()
    normalized = [normalize_concept_id(raw) for raw in raw_ids]
    if len(normalized) != len(set(normalized)):
        raise ValueError("duplicate Concept ID in route")

    concepts: list[dict[str, str]] = []
    for concept_id in sorted(normalized):
        path = (root / f"{concept_id}.md").resolve()
        try:
            path.relative_to(root)
        except ValueError as error:
            raise ValueError(f"Concept escapes bundle root: {concept_id}") from error
        if not path.is_file():
            raise ValueError(f"unknown Concept ID: {concept_id}")
        concepts.append(
            {
                "conceptId": concept_id,
                "sha256": sha256_bytes(path.read_bytes()),
            }
        )

    index_path = root / "index.md"
    index_bytes = index_path.read_bytes()
    index_sha256 = sha256_bytes(index_bytes)
    route_material = json.dumps(
        {"bundleIndexSha256": index_sha256, "concepts": concepts},
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    version_match = re.search(
        rb'^okf_version:\s*["\']?([^"\'\r\n]+)',
        index_bytes,
        flags=re.MULTILINE,
    )
    okf_version = (
        version_match.group(1).decode("utf-8").strip() if version_match else None
    )
    return {
        "schemaVersion": "anti-slop-writing.route-receipt.v1",
        "hashAlgorithm": "sha256",
        "bundleRoot": str(root),
        "okfVersion": okf_version,
        "bundleIndexSha256": index_sha256,
        "conceptCount": len(concepts),
        "concepts": concepts,
        "routeSha256": sha256_bytes(route_material),
        "proofBoundary": (
            "Declared IDs and bytes only; this does not prove read or model "
            "activation. OKF Use requires decision, artifact, and verification "
            "bindings."
        ),
    }


def emit_text(receipt: dict[str, object]) -> None:
    print(
        f"route_sha256={receipt['routeSha256']} "
        f"concepts={receipt['conceptCount']} okf={receipt['okfVersion']}"
    )
    for item in receipt["concepts"]:
        assert isinstance(item, dict)
        print(f"{item['sha256']}  {item['conceptId']}")
    print(str(receipt["proofBoundary"]))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("concept_ids", nargs="+")
    parser.add_argument("--format", choices=("json", "text"), default="json")
    args = parser.parse_args()

    bundle_root = Path(__file__).resolve().parents[1] / "references" / "knowledge"
    try:
        receipt = build_receipt(bundle_root, args.concept_ids)
    except (OSError, UnicodeDecodeError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    if args.format == "json":
        print(json.dumps(receipt, ensure_ascii=False, indent=2))
    else:
        emit_text(receipt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
