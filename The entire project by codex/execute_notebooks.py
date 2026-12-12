from pathlib import Path
import os
import nbformat as nbf
from nbclient import NotebookClient

root = Path(__file__).resolve().parent
os.chdir(root)
nb_path = root / "notebook.ipynb"
nb = nbf.read(nb_path, as_version=4)
client = NotebookClient(nb, timeout=600, kernel_name="python3", allow_errors=False)
client.execute()
nbf.write(nb, nb_path)

collection_path = root / "data_collection.ipynb"
collection = nbf.read(collection_path, as_version=4)
collection.cells = collection.cells[:29] + [cell.copy() for cell in nb.cells]
nbf.write(collection, collection_path)
print("Executed", len(nb.cells), "standalone cells; updated continuation with outputs.")
