# Manual de operación científica y límites del artículo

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
