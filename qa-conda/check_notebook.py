"""Run the reader's notebook, including its existing declared kernelspec."""
import csv
import json
from pathlib import Path
import sys
from jupyter_client.kernelspec import KernelSpecManager
from nbclient import NotebookClient
import nbformat

root = Path.cwd()
spec = KernelSpecManager().get_kernel_spec("clues-a2744")
assert Path(spec.resource_dir).resolve().is_relative_to(Path(sys.prefix).resolve()), spec.resource_dir
nb = nbformat.read(root / "example.ipynb", as_version=4)
nb.cells.insert(0, nbformat.v4.new_code_cell("import sys\nprint(sys.prefix)"))
for cell in nb.cells:
    if cell.cell_type == "code":
        cell.outputs = []
NotebookClient(nb, timeout=360).execute(cwd=str(root))
code = [c for c in nb.cells if c.cell_type == "code"]
assert Path(code[0].outputs[0].text.strip()).resolve() == Path(sys.prefix).resolve()
assert any("f48762521c6eca6b" in o.get("text", "") for c in code for o in c.outputs)
assert any("image/png" in o.get("data", {}) for c in code for o in c.outputs)
with (root / "a2744-results.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 9 and {r["band"] for r in rows} == {"full", "soft", "hard"}
assert any(r["status"] == "upper_limit" and float(r["flux_gamma14"]) > 0 for r in rows)
print(json.dumps(dict(platform=sys.platform, data="f48762521c6eca6b", csv_rows=len(rows), cutout=True, kernel=spec.display_name)), flush=True)
