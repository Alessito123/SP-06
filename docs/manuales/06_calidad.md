# Manual de calidad y control de cambios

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
