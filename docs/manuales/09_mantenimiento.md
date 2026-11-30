# Manual de mantenimiento y recuperación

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
