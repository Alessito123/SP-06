# Manual de usuario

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
