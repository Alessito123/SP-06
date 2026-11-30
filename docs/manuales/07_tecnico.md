# Manual técnico y componentes

## Límites de módulos

| Módulo | Responsabilidad | Interfaz principal |
|---|---|---|
| sp06_crisp/app.py | Selección de vista y configuración Streamlit | Entrada streamlit run |
| documentation.py | Lectura de catálogo y consulta documental | load_catalog, document_path, render |
| workflow.py | Controles, sesión, coordinación de siete fases | render, show_run, evaluate_test |
| protocol_v2.py | Ingesta, particiones, selección web y calibración | read_data, split_panel, evaluate_nested, calibrate |
| modeling.py | Rezagos y protocolo CRISP-DM anterior | prepare, validate, statistical_tests |
| engine.py | Persistencia y predicción local sin ajustar | save_run, load_run, forecast |
| visuals.py | Gráficos, mapa y SHAP | forecast_chart, shap_values, shap_importance |
| reporting.py | Notas, descargas y reportes de corrida | show_table, show_chart, build_report |
| research.py | Orquestación rolling-origin independiente | run, predict_model y CLI |
| research_features.py | Variables históricas y objetivos | features |
| research_models.py | Modelos ajustables y referencias clásicas | learner, baseline |
| research_calibration.py | Cuantil con diagnóstico por muestra insuficiente | quantile |
| science/*.py | Compilación, auditoría y extensión de evidencia | Revisar scripts antes de ejecutar: algunos escriben resultados |

## Contratos de datos y artefactos

read_data recibe bytes y devuelve iso3/year/probability_pct ordenados y validados. split_panel prepara tres rezagos y bloques web. evaluate_nested recibe solo desarrollo y settings; devuelve modelo, nombre, parámetros, folds, scores y trials. save_run escribe un staging temporal dentro de runs/, serializa Skops o JSON XGBoost y publica mediante rename. load_run verifica UUID, nombres de features, versiones y hash del modelo antes de deserializar; carga folds/scores/trials. forecast recibe historia por año, manifiesto y año objetivo; devuelve pronóstico, persistencia y límites, junto con la fila de variables.

## Persistencia web y persistencia científica

Las corridas web incluyen model.skops o model.json, manifest.json, folds.json, scores.json y trials.json. El manifiesto añade FEATURES, target log1p, versiones, hash de modelo, commit, dirty y hashes de cuatro módulos. No todos los JSON tienen hash individual y engine no valida automáticamente cada hash de fuente al cargar: no atribuir una verificación que no existe. El motor científico conserva CSV/JSON y reconstruye modelos desde parámetros por origen; no usa automáticamente los artefactos web ni su selección.

## Estado y concurrencia

workflow.py utiliza st.session_state para configuración, corrida pendiente, resultado de prueba, SHAP y reporte. El dataset se identifica por SHA-256 y las corridas se filtran por esa huella. La ejecución es síncrona; no existe un servicio de tareas independiente, API REST ni agenda automática. Las secuencias y estados del manual expresan ese comportamiento. Los gráficos y caches no sustituyen el almacenamiento de una corrida.

## Extensión y límites

Agregar un modelo requiere especificar unidad, transformación, espacio de búsqueda y validación, además de pruebas de fuga, selección y serialización. No agregar redes neuronales a este artículo por completar un catálogo. Las bandas web usan calibración empírica de validación; los experimentos conformales del artículo son otro procedimiento. Las pruebas y documentación no cambian esas decisiones científicas.
