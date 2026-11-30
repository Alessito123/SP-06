# Verificación de la entrega documental

Fecha: 30 de noviembre de 2026. Rama de trabajo: codex/documentacion-integral-20261130.

## Comprobaciones ejecutadas

| Comprobación | Resultado | Alcance |
|---|---|---|
| Batería científica existente | 13 pruebas aprobadas, 0 fallidas; 9,586 s | Entorno local existente; incluye ajustes breves y reconstrucción de configuraciones seleccionadas |
| Batería documental nueva | 4 pruebas aprobadas, 0 fallidas; 32,174 s | Catálogo, rutas, consulta documental y acceso desde la aplicación principal con AppTest |
| Resolución de dependencias | pip check sin incompatibilidades | Solo el entorno local consultado |
| Métricas archivadas | 260 campos y 65 intervalos verificados | 65 configuraciones y 7800 predicciones; discrepancia máxima de métricas 2,22 × 10⁻¹⁶ |
| Extensión OMS | 38 celdas principales y métricas coherentes | No se descargaron resultados nuevos ni se retocó alfa |
| Diagramas y manuales | Diez de cada uno, con fuentes editables | Representan los módulos y flujos actuales; no agregan modelos |

Los resultados se documentan en pruebas_locales.json, pruebas_documentacion.log y metricas_verificadas.json. La prueba de integración incluye dos búsquedas reducidas en procesos independientes y verificaciones de temporalidad; no repite los 11160 ensayos completos. En esta entrega no se ejecutó una campaña de carga JMeter ni se establece un máximo de peticiones.

## Conservación de evidencia

El commit científico de referencia sigue siendo 56c31dff521ec31aff92231544ac4736dacdd381. No se modifican science/, los CSV de entrenamiento ni los módulos de ajuste y calibración. La modificación de interfaz consiste en una entrada documental que no llama fit. Los archivos personales y editoriales ya modificados por el usuario se conservan y no se incluyen incidentalmente en el commit.

## Revisión documental y editorial

Los tres Word se exportan con Microsoft Word y se inspeccionan visualmente; la herramienta basada en LibreOffice no está disponible en este equipo. Se comprueban ecuaciones nativas, tablas editables, cifras y referencias. El registro final de presentación se guarda en presentacion.json después de cerrar la revisión.

Se corrige el fragmento duplicado de las conclusiones del archivo aportado y se incorpora la descripción del software sin atribuir ganancia predictiva a la documentación. Se mantienen tres tablas, tres figuras y once referencias en cada artículo. Las siete ecuaciones existentes se restauran desde su versión auditada y permanecen editables. El ORCID de Jose se deja vacío.

## Límites y tareas pendientes

La consulta del 30 de noviembre a las instrucciones oficiales RPMESP continuó bloqueada. No se certifican límites, formato ni política lingüística vigentes: https://rpmesp.ins.gob.pe/index.php/rpmesp/pages/view/instrucciones y https://rpmesp.ins.gob.pe/index.php/rpmesp/about/submissions.

La nueva documentación no acredita utilidad clínica, seguridad certificada, capacidad multiusuario ni validación prospectiva. Permanecen pendientes las declaraciones personales verdaderas, la determinación ética institucional y las firmas o formularios exigidos. La información de contribuciones del archivo aportado se conserva como declaración de autores, sin presentarla como comprobación independiente. Los ensayos mayores de tres árboles y la incertidumbre temporal siguen limitados según el artículo.

Se añade un workflow de documentación; su existencia no demuestra ejecución remota exitosa. La situación de GitHub Actions, cuando se consulte, se registra por separado para no confundir pruebas locales con CI.
