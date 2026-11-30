"""Versioned content for the SP-06 documentation package (no model fitting)."""

MANUALS = {
"01_alcance": r"""# Alcance y mapa de entregables

Este paquete permite instalar, operar, probar y mantener SP-06 y explica cómo se relaciona la aplicación con la evidencia del artículo. La documentación describe el código inspeccionado el 30 de noviembre de 2026; no certifica un despliegue hospitalario, una auditoría de seguridad exhaustiva ni capacidad concurrente. Los diagramas representan llamadas y estados observables del programa, no servicios nuevos.

## Tres flujos distintos

| Flujo | Entrada y salida | Alcance |
|---|---|---|
| Aplicación original | app.py en la raíz; CSV por estratos y PostgreSQL opcional | Historia del proyecto; tasas y redes neuronales del protocolo original |
| Web de siete fases | sp06_crisp/app.py → workflow.py; runs/ | Tres rezagos, log1p, cinco folds externos por país, tres internos, selección con persistencia |
| Investigación RPMESP | research.py y science/; archivos CSV y JSON | Rolling-origin 2013–2018; tres o cinco rezagos; nivel o diferencia; extensión OMS retrospectiva |

La opción CRISP-DM histórico de sp06_crisp/app.py constituye otra vista anterior: usa modeling.py, GridSearchCV y HOLDOUT_START=2018. No debe confundirse con el protocolo de redes neuronales de la raíz ni con el rolling-origin del artículo. Los puertos 8501 y 8502 son comandos de despliegue local, no servicios que el repositorio encienda automáticamente.

## Inventario entregado

Se incluyen arquitectura y componentes, cinco secuencias principales y tres diagramas de estados; diez diagramas en total, con fuentes Mermaid y versiones SVG/PNG. Los manuales cubren instalación, usuario, catálogo de errores, pruebas, calidad, mantenimiento, datos, referencia técnica e investigación. Un Word consolida todos los materiales y conserva las tablas editables.

## Autoridad documental

El código y los protocolos JSON definen el comportamiento ejecutable. science/ conserva los resultados científicos congelados. Los manuales describen ese comportamiento sin sustituir los protocolos. Un diagrama de estados es una abstracción documental: no afirma que exista una máquina de estados persistida o un planificador de tareas. Las aprobaciones editoriales y éticas se acreditan fuera del programa.

## Ruta de lectura

El operador comienza por instalación y usuario; el investigador por datos e investigación; el mantenedor por referencia técnica, pruebas, errores y recuperación. La navegación Documentación y manuales de la web permite consultar los textos y descargar diagramas sin entrenar. Los artículos no incluyen los diez diagramas técnicos: el manual separado evita sobrecargar el manuscrito científico.
""",
"02_instalacion": r"""# Manual de instalación

## Requisitos y preparación

Usar Windows y Python 3.12.9 para aproximarse al entorno científico auditado. Git debe estar disponible porque los manifiestos consultan commit y estado del repositorio. Se necesita conexión para instalar paquetes; las pruebas de la extensión OMS usan los archivos archivados y no requieren descargar resultados. El entorno web requiere más dependencias que el científico. No se ha medido un mínimo de RAM o CPU: comenzar con una corrida demostrativa y observar consumo antes de aumentar ensayos.

Conservar una copia del CSV y su hash; comprobar la rama y los cambios locales antes de instalar. No pegar contraseñas ni DATABASE_URL en documentos o capturas. Para repetir una publicación, usar el commit científico 56c31dff521ec31aff92231544ac4736dacdd381 en un checkout independiente; para consultar estos manuales usar la rama documental.

## Instalación de la aplicación web

Ejecutar desde la raíz del repositorio. Si .venv ya contiene un entorno que debe conservarse, crear otro directorio de entorno y adaptar la ruta de todos los comandos.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r sp06_crisp/requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m streamlit run sp06_crisp/app.py --server.address 127.0.0.1 --server.port 8502
```

Abrir http://127.0.0.1:8502. Elegir Protocolo de siete fases o Documentación y manuales. La web es local y el entrenamiento ocurre en la sesión que lo inicia. No hay cola de trabajos, autenticación institucional ni balanceador implementados. No exponer el puerto a Internet sin diseñar y verificar esos controles.

## Entorno científico aislado

```powershell
py -3.12 -m venv .venv_science
.\.venv_science\Scripts\python.exe -m pip install -r sp06_crisp/science/research.requirements.txt -c sp06_crisp/science/dependencies.lock.txt
.\.venv_science\Scripts\python.exe -m pip check
.\.venv_science\Scripts\python.exe -m unittest discover -s sp06_crisp -p "test_*.py" -v
```

La lista científica fija versiones de sus bibliotecas. No contiene todas las dependencias visuales de Streamlit; no usarla sola para abrir la web. La lista web tiene rangos y su resolución no equivale automáticamente al entorno congelado. No actualizar bibliotecas dentro de una réplica sin registrar el nuevo entorno. Guardar python --version y pip freeze como evidencia junto al resultado.

## Aplicación histórica y base de datos

Para la app original: python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501. PostgreSQL es opcional para ese flujo, no es requisito del motor científico ni del guardado de runs/. Si se necesita, crear una base separada, revisar schema.sql y aplicar psql -d p06 -v ON_ERROR_STOP=1 -f schema.sql. Configurar DATABASE_URL mediante secretos y permisos mínimos. No copiar las rutas personales del README como si fueran una instalación universal.

## Verificación de instalación

pip check debe finalizar sin incompatibilidades. La web debe mostrar el dataset y Documentación sin importar un CSV. El panel público tiene 440 filas, 20 países y 2000–2021. Ejecutar las pruebas antes de una corrida de estudio. Una instalación válida no demuestra precisión predictiva ni certifica capacidad para una cantidad de usuarios.
""",
"03_usuario": r"""# Manual de usuario

## Inicio y selección del flujo

Abrir la web local del puerto 8502. En Versión del estudio elegir Protocolo de siete fases para usar workflow.py. Documentación y manuales abre esta documentación sin lanzar entrenamiento. CRISP-DM histórico conserva la vista anterior; sus resultados y fechas no deben mezclarse con el artículo auditado.

## Fase 1 Datos y EDA

Usar el panel público o importar un CSV UTF-8 de hasta 2 MB con iso3, year y probability_pct. Cada país-año debe ser único, iso3 tener tres letras mayúsculas, año entero entre 1900 y 2100 y probabilidad entre 0 y 100. Revisar metadatos, tabla de cobertura, faltantes, series y mapa. Elegir el país de referencia. Los porcentajes son probabilidades agregadas, no tasas por 100 000. Descargar tablas y revisar Interpretabilidad y Explicación antes de entrenar.

## Fases 2 y 7 Entrenamiento y Optuna

Revisar particiones antes de iniciar. En la pestaña Optuna configurar modelos ajustables, número de ensayos, timeout, semilla y rangos. Persistencia entra como referencia elegible. Demostración sirve para comprobar el flujo y no reemplaza un presupuesto científico suficiente. Pulsar Entrenar y guardar corrida. La barra muestra modelo, fold, trial y tiempo; los eventos registran calibración y guardado. No lanzar otra sesión de entrenamiento para el mismo experimento mientras se interpreta el resultado anterior.

La selección usa MAE log medio externo entre todos los candidatos. Si gana persistencia debe mostrarse como método seleccionado; se informa también el mejor ajustable. Una clasificación por error no implica superioridad estadística. El timeout puede dejar menos ensayos de los previstos. Revisar la tabla de trials y distinguir COMPLETE, PRUNED y FAIL. Una corrida solo aparece como guardada después de publicar el directorio completo.

## Fase 3 Evaluación

Seleccionar una corrida guardada para el mismo hash del dataset. Inspeccionar errores por fold. Abrir prueba reservada es una acción explícita de la web, pero 2019–2021 ya fue examinado en el proyecto: no vuelve a ser una prueba desconocida por reiniciar Streamlit. Registrar cuándo se consulta y no usar sus errores para modificar el experimento publicado. Friedman y Wilcoxon son exploratorios con pocos folds y dependencia; no usar p aisladas para afirmar superioridad.

## Fase 4 Explicabilidad

Pulsar Calcular SHAP una vez cargada la corrida. El gráfico global usa desarrollo y el local usa los rezagos del país y año elegido en Motor. Los aportes se expresan en escala logarítmica, no directamente en puntos porcentuales. Los rezagos correlacionados comparten información. SHAP explica la función del modelo, no causalidad epidemiológica. En persistencia el comportamiento es repetir lag1; una explicación compleja no añade validación.

## Fase 6 Motor

Elegir país y año elegible posterior al corte, con tres años observados inmediatamente anteriores. El motor carga un artefacto; no entrena de nuevo. Comparar el pronóstico con persistencia y revisar la banda exploratoria. El ejemplo CLI es python sp06_crisp/engine.py UUID PER 2022. Sustituir UUID por el identificador real; --csv debe señalar exactamente el archivo de la corrida. No rellenar años faltantes con predicciones sin declarar un nuevo protocolo recursivo.

## Fase 5 Reportes

Descargar primero el manifiesto. Para incluir las métricas de prueba, abrir su evaluación; elegir PDF, Word o Excel, seleccionar un país con predicciones y pulsar Preparar reporte. Descargar el resultado generado para esa combinación de corrida, país y formato. Las tablas se descargan en CSV y los gráficos en HTML interactivo o PNG mediante Preparar PNG. Cerrar una sesión puede perder caches y reportes en memoria, pero las corridas publicadas en runs/ permanecen en disco.

## Sustentación y cierre

Sustentación enlaza las siete vistas. Para exponer arquitectura y operación usar Documentación y manuales. Conservar UUID, hash, versiones, semilla y descargas. Cerrar con Ctrl+C en la consola; no borrar corridas para resolver un error de interfaz. El software es de investigación poblacional y no calcula diagnósticos ni decisiones clínicas individuales.
""",
"04_errores": r"""# Manual de errores y solución de incidentes

## Procedimiento de diagnóstico

Registrar fecha, flujo, versión de Python, commit, acción exacta, UUID y mensaje completo. Conservar el CSV original y el manifiesto; retirar secretos y datos personales innecesarios antes de compartir logs. Reproducir primero con el panel público en una sesión nueva. Resolver la causa, repetir la misma acción y anotar el resultado. No editar hashes, versiones o predicciones para saltar una validación.

| Mensaje o síntoma | Causa comprobable | Acción y criterio de recuperación |
|---|---|---|
| cannot import name COUNTRY_NAMES o WDI_METADATA | Archivos de versiones incompatibles o imports desde otra carpeta | Revisar git diff y archivo del traceback; restaurar módulos de un mismo commit sin sobrescribir trabajo; ejecutar desde la raíz y reiniciar Streamlit |
| El CSV supera 2 MB | read_data rechaza el tamaño | Usar panel agregado y columnas requeridas; no aumentar el límite sin evaluar recursos |
| El CSV debe contener iso3, year y probability_pct | Esquema distinto | Exportar UTF-8 con nombres exactos y separador coma; no usar datos de tasas como porcentajes |
| Usa códigos de país de tres letras mayúsculas | ISO incorrecto | Corregir el código contra la fuente y revisar duplicados tras la corrección |
| Años inválidos o probabilidades fuera de rango | Tipos, faltantes o unidades equivocadas | Contrastar con fuente; no recortar datos observados para forzar aceptación |
| Hay claves país-año duplicadas | Más de una fila por unidad analítica | Identificar sexo, causa o edición; armonizar con criterio explícito sin promediar por defecto |
| Se requieren al menos 14 años o cinco países | Panel insuficiente para el protocolo web | Usar datos válidos con cobertura suficiente; no duplicar observaciones para crear folds |
| Optuna no completó trials válidos | Todos fallaron o fueron interrumpidos | Consultar errores, warnings, rangos y timeout; corregir configuración y usar corrida nueva |
| Versiones de dependencias difieren | load_run detecta entorno distinto | Recuperar entorno de manifest.versions; no modificar el manifiesto para forzar carga |
| Modelo no coincide con su huella | Artefacto alterado o incompleto | Restaurar respaldo íntegro y verificar SHA-256; no recalcular hash para legitimar un archivo desconocido |
| Tipo que el motor no admite | Deserialización no autorizada | Cargar solo artefactos locales confiables; no ampliar trusted sin revisión del tipo y su origen |
| Se requieren valores de los tres años previos | Historia incompleta | Elegir año con rezagos observados consecutivos o documentar nueva ingestión |
| Año objetivo anterior al corte | Inferencia incompatible | Elegir año posterior al ajuste; no cambiar cutoff a mano |
| CSV no corresponde al dataset de la corrida | Hash de bytes distinto, incluso LF/CRLF | Usar copia original asociada; comparar valores por separado sin desactivar el control |
| PermissionError al guardar Word | Archivo abierto por Word u otro proceso | Guardar con nombre nuevo o cerrar la copia del usuario con su consentimiento |
| Puerto 8502 ocupado | Otra instancia escucha | Revisar proceso y elegir otro puerto; no terminar procesos ajenos sin identificar |
| Reporte vacío o sin evaluación | Falta abrir prueba o no hay filas del país | Seleccionar corrida y país válidos; revisar la clave de caché y preparar de nuevo |

## Advertencias científicas

Una banda 0–100 % no es un fallo de dibujo: puede ser la salida deliberada por insuficientes bloques conformales. Informar ancho de 100 pp y ausencia de utilidad. Una diferencia cuyo IC incluye cero no demuestra superioridad. Si el mejor candidato es persistencia, conservar ese resultado. No tratar estos avisos como errores que deban desaparecer mediante ajustes de parámetros.

## Escalamiento y cierre

Si persiste un error, conservar una reproducción mínima y ejecutar la prueba correspondiente. Anotar solución, responsable real y versión corregida. No prometer tiempo de recuperación ni soporte continuo sin medición o acuerdo institucional. Ante corrupción, aislar la copia y restaurar respaldo; el procedimiento de mantenimiento describe el orden.
""",
"05_pruebas": r"""# Manual de pruebas y aceptación

## Alcance y niveles

La batería existente comprueba invariantes temporales, referencias, persistencia de modelos y reconstrucción de evidencia. Las pruebas agregadas de documentación comprueban catálogo, rutas, fuentes de diagramas y acceso web sin entrenar. Son controles distintos de una prueba de carga o una auditoría de seguridad. La evidencia de esta entrega se guarda con fecha y entorno en docs/evidencia; leer su resultado, no asumir éxito por la existencia del archivo.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s sp06_crisp -p "test_*.py" -v
.\.venv\Scripts\python.exe -m unittest discover -s tests -p "test_*.py" -v
```

| Caso | Acción | Resultado esperado |
|---|---|---|
| T01 Calendario | Ejecutar test_calendar_and_group_boundaries | 260/60/60 objetivos web; cinco folds; países externos sin solapamiento |
| T02 Futuro | Modificar valores posteriores al corte | Variables anteriores al pronóstico no cambian |
| T03 MASE | Revisar test_mase_uses_training_scale_for_unseen_countries | Escala calculada solo con ajuste |
| T04 Ciclo motor | Entrenar una búsqueda breve en temporal; guardar, cargar y pronosticar | Predicción idéntica antes/después y error ante rezagos faltantes |
| T05 Baselines | Ejecutar referencias con y sin cambios futuros | Persistencia y deriva no acceden al objetivo futuro |
| T06 Ingesta | Probar duplicados y probabilidad 101 | ValueError; ninguna corrida aceptada |
| T07 Conformal | Calibrar con cuatro errores al 90 % corregido | Soporte completo; diagnóstico no informativo |
| T08 OMS | Reajustar con alfa congelado y panel archivado | Coincidencia tolerada; 38 celdas principales y Perú excluido |
| T09 Ridge archivado | Reconstruir seis orígenes del candidato | Coincidencia 1e-10 en test_integration.py |
| T10 Procesos | Dos búsquedas de un ensayo en procesos independientes | Predicciones iguales excluyendo duración |
| T11 Celdas | Auditar todos los archivos de predicciones | Sin duplicados; 120 celdas por configuración; train_end < year |
| T12 Documentación | Ejecutar tests de catálogo y enlaces | Todos los documentos y diez fuentes Mermaid existen |
| T13 Web documental | Abrir Documentación en AppTest | Render sin excepciones ni entrenamiento; diagramas y descargas accesibles |

## Prueba manual de aceptación web

En entorno de prueba abrir Datos, seleccionar el panel público y comprobar 440 filas. Probar un CSV inválido y confirmar el mensaje. Configurar Ridge con un ensayo para un ensayo funcional, no científico. Guardar UUID; reiniciar y cargarlo; comparar Motor y CLI con el mismo CSV. Abrir evaluación una vez, calcular SHAP y exportar los tres formatos. Abrir cada descarga para verificar cifras, país y rango temporal. Anotar cada caso como APROBADO, FALLIDO o NO EJECUTADO con evidencia y duración real. Los manuales no marcan estos casos como aprobados si no se ejecutaron durante la entrega.

## Reconstrucción ampliada

```powershell
.\.venv_science\Scripts\python.exe sp06_crisp/science/verify_artifacts.py --output results/verificacion_nueva.csv
```

Este script reajusta parámetros archivados y compara 7800 pronósticos; no repite la búsqueda completa de 11160 ensayos. Crear un resultado nuevo fuera de science/ y no reemplazar clean_reproduction.csv. La prueba corta entre procesos tampoco acredita convergencia de TPE. El pipeline GitHub Actions science.yml usa Windows, Python 3.12.9 y dependencias congeladas; una ejecución local no equivale a un workflow remoto verde.

## Rendimiento y JMeter

Los documentos JMeter históricos no establecen una capacidad actual universal. Streamlit utiliza WebSocket y sesiones; un GET HTTP exitoso no representa entrenamientos concurrentes. Antes de medir, fijar hardware, versiones, dataset, operación y perfiles de concurrencia. Separar consulta de EDA, inferencia sobre artefacto, exportación y entrenamiento; registrar p50/p95/p99, errores, CPU y RAM. Predefinir límites aceptables y repetir escalones en un entorno dedicado. No se establece máximo de peticiones en esta documentación porque no se ejecutó una campaña de carga representativa.
""",
"06_calidad": r"""# Manual de calidad y control de cambios

## Objetivo y responsabilidad

El control de calidad debe detectar usos incorrectos de datos, pérdidas de reproducibilidad y discrepancias entre interfaz, código y artículo. No equivale a una certificación ISO ni a una autorización clínica. La asignación de responsables humanos corresponde al equipo; este documento define funciones y evidencias sin atribuir tareas personales no confirmadas.

| Dimensión | Criterio verificable | Evidencia |
|---|---|---|
| Corrección funcional | Datos inválidos rechazados y persistencia elegible | Tests de ingestión, selección y motor |
| Validez temporal | Todo predictor precede al objetivo y cada ajuste al año evaluado | Tests de perturbación futura; train_end y protocolo |
| Comparabilidad | Mismas celdas, unidades y baseline para cada comparación | predictions.csv y cálculo de métricas |
| Reproducibilidad | Semillas, versiones, parámetros, hash y commit registrados | Manifest y archivos de pruebas; distinguir entorno sucio |
| Interpretación | IC y selección múltiple declarados; no superioridad sin evidencia | Texto y tablas verificadas contra CSV |
| Mantenibilidad | Límites entre interfaz, motor e investigación explícitos | Catálogo de componentes, diagramas y revisión de cambios |
| Seguridad operativa | Artefactos locales, hash y versiones verificados | engine.load_run; no aceptación de modelos desconocidos |
| Usabilidad | Errores comprensibles y descargas con contexto | Casos manuales y pantalla Documentación |
| Incertidumbre | Cobertura junto con ancho y calibración previa | examined_coverage.csv y protocolo de calibración |

## Puerta de liberación

Antes de etiquetar una versión, revisar diff y limitarlo al alcance autorizado. Ejecutar pip check y pruebas pertinentes; registrar fecha, comandos y exit codes. Verificar que README y manuales señalen el protocolo correcto, revisar enlaces locales, abrir las descargas y renderizar documentos. Ningún archivo congelado debe variar sin una versión científica nueva. Si falla un criterio obligatorio, registrar la incidencia y no declarar cumplimiento global.

## Separación de controles

Una prueba unitaria aprobada no acredita que un pronóstico sea útil. Reproducir parámetros no prueba superioridad; cobertura perfecta con soporte completo no prueba precisión. Un manuscrito con buen formato no resuelve las firmas o la revisión ética. La calidad debe informar qué se midió y qué no. El bloqueo de las normas actuales de RPMESP sigue como limitación editorial, no como una regla asumida.

## Cambios y revisión

Usar ramas independientes y evitar fusiones automáticas en main. Clasificar cambio como editorial, documental, interfaz o científico. Un cambio en la variable objetivo, fuente, selección o calibración requiere protocolo y resultados nuevos, no solo corregir el manual. Mantener originales y añadir versiones; no modificar métricas para mejorar el ranking. Revisar código, documentación y trazabilidad juntos.

## Pendientes que impiden certificaciones mayores

No hay evidencia nueva de carga multiusuario, disponibilidad continua ni autorización clínica. La portabilidad de todas las búsquedas a otros sistemas no está cerrada. Los ensayos 30/60 de tres árboles siguen como extensión exploratoria pendiente. La garantía de cobertura conformal bajo dependencia no queda establecida. Declarar estas limitaciones es parte del control de calidad.
""",
"07_tecnico": r"""# Manual técnico y componentes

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
""",
"08_datos": r"""# Manual de datos y reproducibilidad

## Fuentes y unidades

El panel principal sp06_crisp/wdi_mortality.csv contiene 440 observaciones de 20 países entre 2000 y 2021, indicador SH.DYN.NCOM.ZS de WDI con fuente OMS. El desenlace es probability_pct para ambos sexos: probabilidad nacional porcentual de morir entre 30 y 70 años por cuatro ENT combinadas. No equivale a un conteo de muertes, una tasa estandarizada o una probabilidad clínica individual.

| Campo | Tipo y restricción | Uso |
|---|---|---|
| iso3 | Tres letras mayúsculas; clave junto con year | Identificación y agrupación |
| year | Entero entre 1900 y 2100 | Orden y cortes temporales |
| probability_pct | Número presente entre 0 y 100 | Objetivo agregado |
| lag1, lag2, lag3 | Valores observados consecutivos previos | Motor web y protocolo anterior |
| lag4, lag5 y derivados | Solo en formulaciones científicas correspondientes | Ablaciones; nunca activar implícitamente en engine |
| delta | probability_pct menos lag1 | Objetivo de diferencias del motor científico |

## Ingesta y control

Archivar los bytes originales, la URL, unidad, fecha real de extracción, licencia y edición. Si no se conoce la fecha original, registrarla como no acreditada; no usar la fecha de consulta editorial para inventarla. Validar duplicados, cobertura y calendario antes de construir rezagos. Los saltos temporales invalidan el rezago correspondiente. Una correlación o gráfica no corrige errores de unidad.

## Hash y equivalencia

SHA-256 identifica bytes. La versión LF publicada tiene la huella 26cc4eb59d77493b19d4a0e3d71a3024401c767cd46892f27bcc532d21ac0d70; una copia CRLF puede dar otra huella con los mismos valores. Comparar ambas cosas por separado. El motor web exige el hash de su manifiesto: la equivalencia semántica no autoriza desactivar ese contrato.

```powershell
Get-FileHash sp06_crisp/wdi_mortality.csv -Algorithm SHA256
git rev-parse HEAD
git status --short
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip freeze
```

## Extensión OMS

La extensión NCDMORT3070 utiliza una edición homogénea 2000–2023. El protocolo fija alfa, entrenamiento hasta 2021 y años 2022–2023. Excluye Perú del análisis principal por inspección previa: 19 países y 38 celdas. La edición revisa datos históricos; no es una validación prospectiva con las ediciones disponibles en cada año. Conservar who_release_panel.csv, respuestas originales y extension_protocol.json. No ejecutar scripts que sobrescriben final_audit para solo consultar resultados.

## Evidencia y exportación

comparison.csv y los directorios baselines, ablations, trees y forest_both son evidencia exploratoria. Cada figura debe indicar fuente, unidades, periodo y si el intervalo condiciona a modelos ya elegidos. Exportar datos, configuración y manifiesto juntos. Nunca cargar un modelo de Internet para saltar el entrenamiento. Los documentos con teléfono y correo de autores se distribuyen conforme a su autorización, no como datos de entrenamiento.
""",
"09_mantenimiento": r"""# Manual de mantenimiento y recuperación

## Respaldo antes de cambiar

Separar código, datos de entrada, artefactos de corrida, evidencia científica y documentos editoriales. Respaldar runs/ completo junto con el CSV exacto usado, no solo model.skops. La carpeta runs/ está ignorada por Git: un push no respalda los modelos locales. Los archivos de conexión y contraseñas permanecen fuera del repositorio. En la app original, una copia del código tampoco respalda PostgreSQL.

## Copia verificada de una corrida

Detener nuevas escrituras o elegir una corrida terminada. Copiar su directorio a un destino nuevo y copiar el CSV asociado. Calcular hashes de origen y copia; conservar fecha y manifiesto. Abrir el respaldo con las mismas versiones en un entorno de prueba y comparar un pronóstico conocido. No borrar el original para comprobar el respaldo. El tiempo y pérdida máximos aceptables deben acordarse y medirse; no se fijan RTO o RPO ficticios.

## Restauración

Crear un entorno con manifest.versions y verificar pip check. Restaurar la carpeta UUID completa dentro de runs/ y el CSV original. Consultar list_runs con el hash, cargar con load_run y ejecutar el mismo país-año. Si las versiones no coinciden, recuperar el entorno apropiado; no editar el manifiesto. Si falta un JSON o el hash del modelo falla, recuperar otra copia íntegra. Registrar la incidencia y la evidencia de validación posterior.

## Actualización de dependencias

Crear una rama y un entorno nuevos. Revisar cambios de API de scikit-learn, XGBoost, Skops, Pandas y Streamlit. Ejecutar pruebas de selección, serialización y límites; comparar predicciones antes/después con tolerancia y fuentes conocidas. Una actualización que cambia resultados exige una nueva versión del experimento. Conservar el entorno congelado como referencia y no confundir las listas amplias de la web con el lock científico.

## Operación rutinaria

Antes de una sustentación, verificar arranque, permisos de carpeta, espacio en disco, corrida recuperable y las tres descargas. Revisar warnings y tiempos de corridas nuevas. Limpiar caches solo después de identificar qué es persistente y qué está en sesión. Archivar corridas fallidas sin hacerlas aparecer como completadas. No hay reinicio automático, supervisión 24/7 ni retención administrada implementados; esos procedimientos requerirían una decisión de despliegue aparte.

## PostgreSQL histórico

Si se usa, respaldar con pg_dump de la base correcta y probar restauración en otra base; revisar esquema y permisos antes de abrir la app original. No publicar URI, claves o pgpass. Esta operación pertenece al despliegue histórico y no se necesita para reproducir los CSV del artículo.
""",
"10_investigacion": r"""# Manual de operación científica y límites del artículo

## Consultar evidencia sin modificarla

Leer science/protocol.json, comparison.csv y final_audit/INFORME_FINAL.md. El commit científico de referencia es 56c31dff521ec31aff92231544ac4736dacdd381. La web puede mostrar el ranking archivado, pero no genera por interacción una evaluación confirmatoria. No interpretar el resultado GroupKFold web como si fuese el rolling-origin publicado.

## Experimento exploratorio nuevo

Crear una carpeta que todavía no exista. El comando siguiente es un ejemplo funcional reducido y no reproduce todo el artículo ni valida convergencia de Optuna.

```powershell
.\.venv_science\Scripts\python.exe sp06_crisp/research.py --output results/exploracion_nueva --models Ridge --budgets 1 --features lag3
```

run exige una salida nueva y escribe predicciones parciales y trials conforme avanza. Solo al terminar emite resumen y manifiesto. Un directorio con predictions.csv pero sin manifest.json no equivale a un experimento completo. No reusar rutas baselines, ablations, trees, forest_both o final_audit. No seleccionar un candidato por error de 2019–2021 ni modificar alfa usando la extensión OMS.

## Interpretación del cierre histórico

Se conservan 65 configuraciones y once métodos. Ridge con cinco rezagos, diferencias y 60 ensayos obtuvo MAE 0,3076 pp frente a 0,3167 de persistencia; la diferencia −0,0091 tiene un IC95 % que incluye cero. La extensión OMS conserva esa incertidumbre. Los métodos sencillos no son resultados fallidos: constituyen comparadores científicos necesarios. La elección entre múltiples experimentos y solo seis años limita la inferencia.

## Calibración y evaluación

Evaluar cobertura junto con ancho, por país y año. Calibrar solo con observaciones previas y no con las mismas celdas evaluadas. Una banda de soporte completo es un diagnóstico de falta de información, no una garantía operativa útil. La cobertura agrupada de persistencia de 60 % en 2020 y 55 % en 2021 está por debajo de 90 %. La documentación añadida no recalibra esas bandas ni demuestra una mejora predictiva.

## Manuscrito y declaraciones

Los artículos español e inglés se actualizan editorialmente con el alcance de la documentación, sin añadir los diagramas técnicos como resultados epidemiológicos. La norma actual de RPMESP no pudo certificarse por bloqueo del portal oficial. Contribuciones personales, determinación ética, originalidad, envío simultáneo y firmas deben ser verdaderos y acreditables; no se completan mediante invenciones. Las declaraciones incluidas en un archivo aportado por autores se conservan como tales, no como auditoría independiente de autoría.
"""
}

DIAGRAMS = [
{"id":"01_arquitectura","title":"Arquitectura de despliegue y separación de flujos","type":"flow","nodes":[["U","Analista\nNavegador local",0,0],["WEB","Streamlit 8502\nsp06_crisp/app.py",1,0],["DOC","Documentación\ndocumentation.py + docs/",2,0],["WF","Siete fases\nworkflow.py",0,1],["OLD","CRISP histórico\nmodeling.py",1,1],["CLI","Investigación por CLI\nresearch.py",2,1],["RUN","Corridas web\nruns/ UUID + modelo",0,2],["SCI","Evidencia científica\nscience/ CSV + JSON",2,2],["SRC","WDI y OMS\npaneles archivados",1,2],["ROOT","App original 8501\napp.py + PostgreSQL opcional",1,3]],"edges":[["U","WEB"],["WEB","DOC"],["WEB","WF"],["WEB","OLD"],["WF","RUN"],["SRC","WF"],["SRC","CLI"],["CLI","SCI"]],"note":"Procesos locales; CLI independiente de Streamlit. PostgreSQL solo en el flujo original. No existe una API REST ni una cola de entrenamiento."},
{"id":"02_componentes","title":"Componentes y contratos entre módulos","type":"flow","nodes":[["APP","app.py\nEnrutamiento de vistas",1,0],["UI","workflow.py\nSesión y coordinación",0,1],["DOC","documentation.py\nCatálogo de manuales",2,1],["PRO","protocol_v2.py\nValidar · dividir · ajustar",0,2],["ENG","engine.py\nGuardar · cargar · inferir",1,2],["VIS","visuals.py + reporting.py\nSHAP · gráficos · reportes",2,2],["RES","research.py\nRolling-origin por consola",1,3],["RFE","research_features.py\nRezagos y diferencias",0,4],["RMO","research_models.py\nLearners y baselines",1,4],["RCA","research_calibration.py\nCuantiles temporales",2,4]],"edges":[["APP","UI"],["APP","DOC"],["UI","PRO"],["UI","ENG"],["UI","VIS"],["RES","RFE"],["RES","RMO"],["RES","RCA"]],"note":"protocol_v2 y research comparten lectura validada, pero aplican protocolos distintos. Los archivos de ciencia no son corridas Skops del motor web."},
{"id":"03_secuencia_datos","title":"Secuencia de carga y validación del panel","type":"sequence","actors":["Analista","workflow","read_data","split_panel","EDA"],"messages":[[0,1,"Seleccionar CSV o panel público"],[1,2,"Enviar bytes (límite 2 MB)"],[2,2,"Validar esquema, claves y porcentajes"],[2,1,"Devolver panel o ValueError"],[1,3,"Construir rezagos y bloques"],[3,1,"Devolver calendario y observaciones"],[1,4,"Mostrar cobertura, mapa y series"],[4,0,"Explicaciones y descargas"]],"note":"Ante error de datos no se inicia entrenamiento. El mapa no modifica las observaciones."},
{"id":"04_secuencia_entrenamiento","title":"Secuencia de entrenamiento y publicación de corrida","type":"sequence","actors":["Analista","workflow","evaluate_nested","calibrate","save_run"],"messages":[[0,1,"Configurar e iniciar"],[1,2,"Solo desarrollo y settings"],[2,2,"5 folds; Optuna y 3 grupos internos"],[2,1,"Eventos y progreso por trial"],[2,2,"Comparar persistencia y ajustables"],[2,1,"Modelo ganador y tablas"],[1,3,"Errores de validación 2016–2018"],[3,1,"Radio empírico de banda"],[1,4,"Modelo, metadatos y tablas"],[4,4,"Staging, hash, manifiesto y rename"],[4,1,"UUID de corrida completa"],[1,0,"Mostrar selección y mejor ajustable"]],"note":"Síncrona y en sesión. Timeout/FAIL puede impedir completar; no existe cola ni reanudación automática de una búsqueda interrumpida."},
{"id":"05_secuencia_motor","title":"Secuencia de recuperación e inferencia","type":"sequence","actors":["CLI o web","load_run","Disco","forecast","Salida"],"messages":[[0,1,"Solicitar UUID"],[1,2,"Leer manifest y modelo"],[1,1,"Validar versiones, features y hash"],[1,0,"Modelo, manifiesto y tablas"],[0,3,"Historia observada y año"],[3,3,"Revisar corte, 3 rezagos y soporte"],[3,3,"Predict → expm1 → clip 0–100"],[3,4,"Modelo, persistencia y banda"],[4,0,"JSON CLI o gráfico web"]],"note":"No llama fit. El CLI comprueba además el hash del CSV. Un año con historia incompleta produce error, no una imputación automática."},
{"id":"06_secuencia_reportes","title":"Secuencia de evaluación y exportación","type":"sequence","actors":["Analista","workflow","evaluate_test","build_report","Descarga"],"messages":[[0,1,"Abrir evaluación explícitamente"],[1,2,"Corrida, prueba y escala de desarrollo"],[2,1,"Métricas y predicciones por celda"],[1,1,"Conservar en sesión por UUID"],[0,1,"País + PDF / Word / Excel"],[1,3,"Datos, tablas y gráfico"],[3,1,"Bytes, extensión y MIME"],[1,4,"Ofrecer descarga preparada"],[4,0,"Archivo del país y corrida elegidos"]],"note":"El periodo ya examinado no se convierte en prueba desconocida. La exportación no vuelve a seleccionar modelos."},
{"id":"07_secuencia_ciencia","title":"Secuencia de experimento rolling-origin independiente","type":"sequence","actors":["Investigador","research.run","Features / modelos","Optuna","Archivos nuevos"],"messages":[[0,1,"CLI: output nuevo, modelos y presupuesto"],[1,2,"Panel archivado y variables previas"],[1,1,"Para cada origen 2013–2018"],[1,3,"3 años internos; MAE en pp"],[3,2,"Fit solo con años anteriores"],[3,1,"Parámetros y trials"],[1,2,"Reajustar y predecir año externo"],[1,4,"Predicciones parciales y trials"],[1,1,"Métricas, bootstrap y calibración previa"],[1,4,"Resumen y manifest al terminar"]],"note":"No participa engine.load_run ni la selección web. Un directorio parcial no es un experimento completo. No se sobrescribe science/."},
{"id":"08_estados_datos","title":"Estados del panel y elegibilidad","type":"state","nodes":[["S","Sin panel elegido",1,0],["R","Bytes recibidos",1,1],["E","Datos rechazados\nMensaje de validación",0,2],["V","Panel válido",2,2],["I","Cobertura insuficiente\nSin folds elegibles",0,3],["P","Rezagos y bloques listos\nEntrenamiento habilitable",2,3]],"edges":[["S","R","cargar"],["R","E","inválido"],["R","V","validar"],["V","I","sin cobertura"],["V","P","cobertura válida"],["E","R","corregir archivo"]],"note":"Abstracción del flujo de validación; no existe una tabla persistida de estos estados."},
{"id":"09_estados_corrida","title":"Estados de entrenamiento y artefacto","type":"state","nodes":[["C","Configurada",1,0],["T","Ajustando folds\nTrials COMPLETE / PRUNED / FAIL",1,1],["F","Fallida o interrumpida\nNo publicar corrida",0,2],["M","Ganador seleccionado\nAjuste final",2,2],["B","Calibrando en validación",2,3],["W","Staging temporal",1,4],["G","Guardada por UUID",1,5]],"edges":[["C","T","iniciar"],["T","F","sin éxito / interrupción"],["T","M","selección válida"],["M","B","modelo ajustado"],["B","W","metadatos"],["W","G","rename completo"],["W","F","error de escritura"]],"note":"Un trial PRUNED no implica que toda la corrida haya fallado. La publicación completa ocurre después del rename; no hay pausa/reanudación automática."},
{"id":"10_estados_inferencia","title":"Estados de carga evaluación y reporte","type":"state","nodes":[["S","Sin corrida",1,0],["L","Validando artefacto",1,1],["X","Carga rechazada\nHash / versiones / archivos",0,2],["R","Corrida lista",2,2],["I","Inferencia disponible\nSi hay 3 rezagos y año válido",2,3],["E","Evaluación abierta\nResultados en sesión",0,3],["P","Reporte preparado\nPaís + corrida + formato",0,4],["D","Archivo descargable",1,5]],"edges":[["S","L","elegir UUID"],["L","X","incompatible"],["L","R","correcta"],["R","I","pronosticar"],["R","E","acción explícita"],["E","P","preparar exportación"],["P","D","bytes listos"]],"note":"Motor y evaluación pueden consultarse por separado. Cambiar país, corrida o formato requiere preparar el reporte correspondiente."}
]
