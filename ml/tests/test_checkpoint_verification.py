import hashlib
import pytest
from scripts.verify_checkpoint import verify

def test_checkpoint_sha256_verification(tmp_path):
    artifact = tmp_path / "checkpoint.pt"
    artifact.write_bytes(b"trusted test artifact")
    expected = hashlib.sha256(artifact.read_bytes()).hexdigest()
    manifest = verify(artifact, "all", expected)
    assert manifest["integrity_check"] == "passed"
    assert manifest["provenance_check"] == "not_independently_established"
    assert manifest["production_approval"] is False

def test_checkpoint_hash_mismatch_fails(tmp_path):
    artifact = tmp_path / "checkpoint.pt"
    artifact.write_bytes(b"artifact")
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        verify(artifact, "all", "0" * 64)

def test_checkpoint_requires_trusted_digest(tmp_path):
    artifact = tmp_path / "checkpoint.pt"
    artifact.write_bytes(b"artifact")
    with pytest.raises(ValueError, match="64-character SHA-256"):
        verify(artifact, "nih", "unknown")
