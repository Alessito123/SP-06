# Manual de pruebas y aceptación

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
