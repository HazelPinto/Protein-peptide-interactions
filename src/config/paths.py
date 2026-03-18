from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
RAW = DATA / "raw"
INTERIM = DATA / "interim"
PROCESSED = DATA / "processed"
OUTPUTS = ROOT / "outputs"

JSON_TRAIN = {
    5: RAW / "json_train" / "cincoa.json",
    6: RAW / "json_train" / "seisa.json",
    7: RAW / "json_train" / "sietea.json",
    8: RAW / "json_train" / "ochoa.json",
    9: RAW / "json_train" / "nuevea.json",
    10: RAW / "json_train" / "dieza.json",
}

JSON_TEST = {
    5: RAW / "json_test" / "cincob.json",
    6: RAW / "json_test" / "seisb.json",
    7: RAW / "json_test" / "sieteb.json",
    8: RAW / "json_test" / "ochob.json",
    9: RAW / "json_test" / "nueveb.json",
    10: RAW / "json_test" / "diezb.json",
}

NEGATOME_ARFF = {
    5: {
        "sum": RAW / "negatome_arff" / "Lat5_sum_balanced.arff",
        "concat": RAW / "negatome_arff" / "Lat5_concat_balanced.arff",
    },
    6: {
        "sum": RAW / "negatome_arff" / "Lat6_sum_balanced.arff",
        "concat": RAW / "negatome_arff" / "Lat6_concat_balanced.arff",
    },
    7: {
        "sum": RAW / "negatome_arff" / "Lat7_sum_balanced.arff",
        "concat": RAW / "negatome_arff" / "Lat7_concat_balanced.arff",
    },
    8: {
        "sum": RAW / "negatome_arff" / "Lat8_sum_balanced.arff",
        "concat": RAW / "negatome_arff" / "Lat8_concat_balanced.arff",
    },
    9: {
        "sum": RAW / "negatome_arff" / "Lat9_sum_balanced.arff",
        "concat": RAW / "negatome_arff" / "Lat9_concat_balanced.arff",
    },
    10: {
        "sum": RAW / "negatome_arff" / "Lat10_sum_balanced.arff",
        "concat": RAW / "negatome_arff" / "Lat10_concat_balanced.arff",
    },
}

PEPTIDE_LIST = RAW / "peptidelist.txt"
PEPTIDE_LIST_TRAIN = RAW / "peptidelist20180501.txt"

COMPLEJOS = RAW / "complejos"
COMPLEJOS_ENTRENAMIENTO = RAW / "complejos_entrenamiento"

IDS_DIR = INTERIM / "ids"
MANIFESTS_DIR = INTERIM / "manifests"
REPORTS_DIR = INTERIM / "reports"

RCC_DIR = PROCESSED / "rcc"
RCC_PEPTIDE_DIR = RCC_DIR / "peptido_e"
RCC_PROTEIN_DIR = RCC_DIR / "proteina_e"
CASES_DIR = PROCESSED / "cases"

for p in [IDS_DIR, MANIFESTS_DIR, REPORTS_DIR, RCC_PEPTIDE_DIR, RCC_PROTEIN_DIR, CASES_DIR, OUTPUTS]:
    p.mkdir(parents=True, exist_ok=True)

# Ajusta estas rutas locales en tu máquina:
RCC_JAVA_SRC = Path("/media/erik002/Algoritmos/RCC-master/src")
TOMITA_BIN = Path("/home/erik002/quick-cliques/bin/")
