# Manual de errores y solución de incidentes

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
