

## Estructura

- `data/raw/`: archivos originales (`.txt`, `.json`, `.arff`, `.pdb`)
- `data/interim/`: manifiestos, listas de IDs y auditorías
- `data/processed/`: RCC generados y datasets finales (`.pkl`)
- `notebooks/`: notebooks limpios para exploración
- `notebooks/original/`: copia de tus notebooks originales
- `src/`: lógica reutilizable
- `scripts/`: puntos de entrada para correr el pipeline
- `outputs/`: métricas, figuras y runs de AutoML

## Flujo sugerido

1. Copia tus archivos a `data/raw/`
2. Ajusta rutas base en `src/config/paths.py`
3. Genera IDs / manifiestos
4. Genera RCC
5. Construye los casos 1–4
6. Entrena y evalúa modelos

## Comandos sugeridos

```bash
python scripts/run_prepare_ids.py
python scripts/run_build_manifest.py
python scripts/run_generate_rcc_peptide.py
python scripts/run_generate_rcc_protein.py
python scripts/run_audit_rcc.py

python scripts/run_build_case1.py
python scripts/run_build_case2.py
python scripts/run_build_case3.py
python scripts/run_build_case4.py

python scripts/run_train_all_cases.py
```

