# Alcance y mapa de entregables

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
