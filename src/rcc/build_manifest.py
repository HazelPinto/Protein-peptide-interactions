from __future__ import annotations

from src.config.paths import PEPTIDE_LIST_TRAIN, MANIFESTS_DIR
from src.utils.io import read_lines, write_lines

def parse_training_lines(lines: list[str]) -> list[dict]:
    rows = []
    for line in lines:
        if not line.strip():
            continue
        rows.append({
            "pdb_id": line[:4].upper(),
            "protein_chain": line[4:5].strip(),
            "peptide_chain": line[6:7].strip(),
        })
    return rows

def build_training_manifest() -> list[str]:
    rows = parse_training_lines(read_lines(PEPTIDE_LIST_TRAIN))
    manifest = [
        f"{row['pdb_id']} {row['protein_chain']} {row['peptide_chain']}"
        for row in rows
    ]
    write_lines(MANIFESTS_DIR / "ENTRENAMIENTOPAO.txt", manifest)
    return manifest

def main() -> None:
    manifest = build_training_manifest()
    print(f"Manifest de entrenamiento generado con {len(manifest)} entradas.")

if __name__ == "__main__":
    main()
