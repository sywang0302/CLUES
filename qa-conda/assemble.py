"""Reconstruct the tested release using the unchanged public science data."""
import hashlib
import json
from pathlib import Path
import sys
from zipfile import ZipFile

def digest(stream):
    value = hashlib.sha256()
    for chunk in iter(lambda: stream.read(2**20), b""):
        value.update(chunk)
    return value.hexdigest()

old, patch, new = map(Path, sys.argv[1:])
with old.open("rb") as previous, ZipFile(patch) as edits, new.open("wb") as out:
    plan = json.loads(edits.read("layout.json"))
    assert digest(previous) == plan["old"]
    for i, (start, size) in enumerate(plan["spans"]):
        out.write(edits.read(str(i)))
        previous.seek(start)
        while size:
            chunk = previous.read(min(size, 2**20))
            assert chunk
            out.write(chunk)
            size -= len(chunk)
    out.write(edits.read("tail"))
with new.open("rb") as result:
    assert digest(result) == plan["new"]
print("Verified full ZIP", plan["new"], flush=True)
