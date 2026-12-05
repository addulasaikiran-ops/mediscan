"""Verify a local TorchXRayVision checkpoint against a trusted SHA-256."""
from __future__ import annotations
import argparse, hashlib, json, re
from datetime import datetime, timezone
from pathlib import Path
from medvision_ml.model_registry import candidate

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def verify(path: Path, model: str, expected_sha256: str) -> dict:
    metadata = candidate(model)
    if not path.is_file() or path.stat().st_size == 0:
        raise ValueError("Checkpoint must be an existing, non-empty regular file.")
    if not re.fullmatch(r"[0-9a-fA-F]{64}", expected_sha256):
        raise ValueError("Provide a 64-character SHA-256 from a trusted, independently verified source.")
    actual = sha256_file(path)
    if actual.lower() != expected_sha256.lower():
        raise ValueError(f"SHA-256 mismatch: expected {expected_sha256.lower()}, got {actual}")
    return {
        "candidate": model, "weights_name": metadata["weights_name"],
        "architecture": metadata["architecture"], "source_url": metadata["source_url"],
        "checkpoint_file": path.name, "sha256": actual, "size_bytes": path.stat().st_size,
        "verified_at_utc": datetime.now(timezone.utc).isoformat(),
        "integrity_check": "passed", "provenance_check": "not_independently_established",
        "license_check": "pending", "production_approval": False,
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=("all", "nih"), required=True)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--expected-sha256", required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    manifest = verify(args.checkpoint, args.model, args.expected_sha256)
    rendered = json.dumps(manifest, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)

if __name__ == "__main__":
    main()
