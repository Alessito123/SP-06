# Documentación integral de SP06

Documentación de instalación, operación, pruebas y mantenimiento basada en el código. Los diagramas describen los flujos actuales; no agregan servicios ni modifican experimentos científicos.

## Manuales
- [Alcance y mapa de entregables](manuales/01_alcance.md)
- [Manual de instalación](manuales/02_instalacion.md)
- [Manual de usuario](manuales/03_usuario.md)
- [Manual de errores y solución de incidentes](manuales/04_errores.md)
- [Manual de pruebas y aceptación](manuales/05_pruebas.md)
- [Manual de calidad y control de cambios](manuales/06_calidad.md)
- [Manual técnico y componentes](manuales/07_tecnico.md)
- [Manual de datos y reproducibilidad](manuales/08_datos.md)
- [Manual de mantenimiento y recuperación](manuales/09_mantenimiento.md)
- [Manual de operación científica y límites del artículo](manuales/10_investigacion.md)

## Diagramas
- [Arquitectura de despliegue y separación de flujos](diagramas/01_arquitectura.mmd) · [SVG](diagramas/01_arquitectura.svg) · [PNG](diagramas/01_arquitectura.png)
- [Componentes y contratos entre módulos](diagramas/02_componentes.mmd) · [SVG](diagramas/02_componentes.svg) · [PNG](diagramas/02_componentes.png)
- [Secuencia de carga y validación del panel](diagramas/03_secuencia_datos.mmd) · [SVG](diagramas/03_secuencia_datos.svg) · [PNG](diagramas/03_secuencia_datos.png)
- [Secuencia de entrenamiento y publicación de corrida](diagramas/04_secuencia_entrenamiento.mmd) · [SVG](diagramas/04_secuencia_entrenamiento.svg) · [PNG](diagramas/04_secuencia_entrenamiento.png)
- [Secuencia de recuperación e inferencia](diagramas/05_secuencia_motor.mmd) · [SVG](diagramas/05_secuencia_motor.svg) · [PNG](diagramas/05_secuencia_motor.png)
- [Secuencia de evaluación y exportación](diagramas/06_secuencia_reportes.mmd) · [SVG](diagramas/06_secuencia_reportes.svg) · [PNG](diagramas/06_secuencia_reportes.png)
- [Secuencia de experimento rolling-origin independiente](diagramas/07_secuencia_ciencia.mmd) · [SVG](diagramas/07_secuencia_ciencia.svg) · [PNG](diagramas/07_secuencia_ciencia.png)
- [Estados del panel y elegibilidad](diagramas/08_estados_datos.mmd) · [SVG](diagramas/08_estados_datos.svg) · [PNG](diagramas/08_estados_datos.png)
- [Estados de entrenamiento y artefacto](diagramas/09_estados_corrida.mmd) · [SVG](diagramas/09_estados_corrida.svg) · [PNG](diagramas/09_estados_corrida.png)
- [Estados de carga evaluación y reporte](diagramas/10_estados_inferencia.mmd) · [SVG](diagramas/10_estados_inferencia.svg) · [PNG](diagramas/10_estados_inferencia.png)

## Word y evidencia
[Entregables técnicos consolidados](entregables/SP06_Diagramas_y_Manuales.docx)

Los artículos y el informe de verificación se entregan en la misma carpeta. Revisar evidencia/ antes de atribuir pruebas ejecutadas.

Para regenerar: instalar docs/requirements-build.txt y ejecutar python tools/build_project_docs.py. El generador no ajusta modelos ni modifica science/.
