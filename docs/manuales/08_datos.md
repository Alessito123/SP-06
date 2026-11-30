# Manual de datos y reproducibilidad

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
