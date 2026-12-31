"""Ensure retained catalog calculation scripts preserve their source bytes."""
import hashlib
import json
from pathlib import Path


def test_retained_reference_script_identity():
    """The local copies must agree with the recorded immutable catalog blobs."""
    manifest = json.loads(Path("cases/reference_sources.json").read_text(encoding="utf-8"))
    assert len(manifest) >= 5
    assert len({row["path"] for row in manifest}) == len(manifest)
    for row in manifest:
        data = Path(row["path"]).read_bytes()
        digest = hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
        assert digest == row["git_blob"], row["path"]
        assert row["source"].startswith("https://github.com/")
        assert Path(row["path"]).with_name("README.md").is_file()
