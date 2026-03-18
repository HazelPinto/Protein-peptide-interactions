from __future__ import annotations

import os
import subprocess
from pathlib import Path
from typing import Literal

from tqdm import tqdm

from src.config.paths import (
    RCC_JAVA_SRC,
    TOMITA_BIN,
    MANIFESTS_DIR,
    COMPLEJOS_ENTRENAMIENTO,
    RCC_PEPTIDE_DIR,
    RCC_PROTEIN_DIR,
)
from src.utils.io import read_lines

ManifestType = Literal["peptide", "protein"]

def _read_manifest(path: Path | None = None) -> list[dict]:
    manifest_path = path or (MANIFESTS_DIR / "ENTRENAMIENTOPAO.txt")
    rows = []
    for line in read_lines(manifest_path):
        pdb_id, protein_chain, peptide_chain = line.split()
        rows.append(
            {"pdb_id": pdb_id, "protein_chain": protein_chain, "peptide_chain": peptide_chain}
        )
    return rows

def _build_command(pdb_file: Path, chain: str) -> list[str]:
    return [
        "java",
        "main",
        "-pdb",
        str(pdb_file),
        "-chain",
        str(chain),
        "-pathTomita",
        str(TOMITA_BIN),
    ]

def generate_rcc(kind: ManifestType = "peptide", manifest_path: Path | None = None) -> None:
    rows = _read_manifest(manifest_path)
    os.chdir(RCC_JAVA_SRC)

    for row in tqdm(rows, desc=f"Generating {kind} RCC"):
        chain = row["peptide_chain"] if kind == "peptide" else row["protein_chain"]
        out_dir = RCC_PEPTIDE_DIR if kind == "peptide" else RCC_PROTEIN_DIR
        out_path = out_dir / f"{row['pdb_id']}-chain-{chain}.rcc"
        pdb_file = COMPLEJOS_ENTRENAMIENTO / f"{row['pdb_id']}.pdb"
        cmd = _build_command(pdb_file, chain)
        with open(out_path, "w", encoding="utf-8") as f:
            subprocess.run(cmd, stdout=f, stderr=subprocess.DEVNULL, check=False)

def main(kind: ManifestType = "peptide") -> None:
    generate_rcc(kind=kind)

if __name__ == "__main__":
    main()
