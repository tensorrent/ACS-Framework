from pathlib import Path
import hashlib, json
p = Path(__file__).resolve().parent
s = json.loads((p / "census-status.json").read_text())
parts = []
for part in s["public_evidence_parts"]:
    b = (p / part["file"]).read_bytes()
    assert len(b) == part["bytes"] and hashlib.sha256(b).hexdigest() == part["sha256"]
    parts.append(b)
data = b"".join(parts)
assert hashlib.sha256(data).hexdigest() == s["public_evidence_archive_sha256"]
out = p / "mathematical-evidence.zip"
if out.exists():
    assert out.read_bytes() == data
else:
    out.write_bytes(data)
print("Verified:", out.name, len(data), "bytes")
