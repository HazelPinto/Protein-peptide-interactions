from __future__ import annotations

from pathlib import Path
from src.config.paths import PEPTIDE_LIST, PEPTIDE_LIST_TRAIN, IDS_DIR
from src.utils.io import read_lines, write_lines
from src.utils.validation import check_duplicates

def extract_pdb_ids(peptide_list_path: Path, uppercase: bool = True, add_pdb_suffix: bool = False) -> list[str]:
    ids = [line[:4] for line in read_lines(peptide_list_path) if line.strip()]
    if uppercase:
        ids = [x.upper() for x in ids]
    if add_pdb_suffix:
        ids = [f"{x}.pdb" for x in ids]
    return ids

def write_default_id_files() -> dict[str, Path]:
    ids = extract_pdb_ids(PEPTIDE_LIST)
    ids_train = extract_pdb_ids(PEPTIDE_LIST_TRAIN)
    ids_csv_path = IDS_DIR / "ids_c.txt"
    ids_train_path = IDS_DIR / "ids_train.txt"
    write_lines(ids_train_path, ids_train)
    ids_csv_path.write_text(",".join(ids), encoding="utf-8")
    return {"ids_c": ids_csv_path, "ids_train": ids_train_path}

def main() -> None:
    outputs = write_default_id_files()
    ids = extract_pdb_ids(PEPTIDE_LIST)
    dup = check_duplicates(ids)
    print("Archivos generados:")
    for name, path in outputs.items():
        print(f" - {name}: {path}")
    print(f"IDs leídos: {len(ids)}")
    print(f"Duplicados: {dup if dup else 'ninguno'}")

if __name__ == "__main__":
    main()
