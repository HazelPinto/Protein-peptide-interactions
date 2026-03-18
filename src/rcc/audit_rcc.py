from __future__ import annotations

from pathlib import Path
from src.config.paths import MANIFESTS_DIR, RCC_PEPTIDE_DIR, RCC_PROTEIN_DIR, REPORTS_DIR
from src.utils.io import read_lines, write_lines

def expected_rcc_files(kind: str = "peptide") -> list[str]:
    rows = [line.split() for line in read_lines(MANIFESTS_DIR / "ENTRENAMIENTOPAO.txt")]
    expected = []
    for pdb_id, protein_chain, peptide_chain in rows:
        chain = peptide_chain if kind == "peptide" else protein_chain
        expected.append(f"{pdb_id}-chain-{chain}.rcc")
    return expected

def find_missing(kind: str = "peptide") -> list[str]:
    expected = expected_rcc_files(kind)
    folder = RCC_PEPTIDE_DIR if kind == "peptide" else RCC_PROTEIN_DIR
    existing = [p.name for p in folder.glob("*.rcc")]
    missing = [name for name in expected if name not in existing]
    report = REPORTS_DIR / f"missing_{kind}_rcc.txt"
    write_lines(report, missing)
    return missing

def get_nth(filename: str | Path, n: int) -> str:
    with open(filename, encoding="utf-8") as lines:
        for idx, line in enumerate(lines, 1):
            if idx == n:
                return line.rstrip("\n")
    raise ValueError(f"file {filename} only has {idx} lines")

def main() -> None:
    for kind in ["peptide", "protein"]:
        missing = find_missing(kind)
        print(f"{kind}: faltantes = {len(missing)}")

if __name__ == "__main__":
    main()
