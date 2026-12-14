# Executes all ordinary Python cells in sequence, independently per notebook.
from pathlib import Path
import json, os, sys, contextlib, io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
os.chdir(root)
for file in sorted((root/"notebooks").glob("*.ipynb")):
    nb=json.loads(file.read_text())
    assert nb["nbformat"]==4
    env={"__name__":"__main__"}
    for idx, cell in enumerate(nb["cells"]):
        if cell["cell_type"]=="code":
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(compile("".join(cell["source"]),f"{file.name}:cell{idx}","exec"),env)
            except Exception as e:
                raise RuntimeError(f"Failed {file.name} cell {idx}") from e
    plt.close("all")
    print("PASS",file.name)
