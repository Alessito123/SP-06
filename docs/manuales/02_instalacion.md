# Manual de instalación

## Requisitos y preparación

Usar Windows y Python 3.12.9 para aproximarse al entorno científico auditado. Git debe estar disponible porque los manifiestos consultan commit y estado del repositorio. Se necesita conexión para instalar paquetes; las pruebas de la extensión OMS usan los archivos archivados y no requieren descargar resultados. El entorno web requiere más dependencias que el científico. No se ha medido un mínimo de RAM o CPU: comenzar con una corrida demostrativa y observar consumo antes de aumentar ensayos.

Conservar una copia del CSV y su hash; comprobar la rama y los cambios locales antes de instalar. No pegar contraseñas ni DATABASE_URL en documentos o capturas. Para repetir una publicación, usar el commit científico 56c31dff521ec31aff92231544ac4736dacdd381 en un checkout independiente; para consultar estos manuales usar la rama documental.

## Instalación de la aplicación web

Ejecutar desde la raíz del repositorio. Si .venv ya contiene un entorno que debe conservarse, crear otro directorio de entorno y adaptar la ruta de todos los comandos.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r sp06_crisp/requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m streamlit run sp06_crisp/app.py --server.address 127.0.0.1 --server.port 8502
```

Abrir http://127.0.0.1:8502. Elegir Protocolo de siete fases o Documentación y manuales. La web es local y el entrenamiento ocurre en la sesión que lo inicia. No hay cola de trabajos, autenticación institucional ni balanceador implementados. No exponer el puerto a Internet sin diseñar y verificar esos controles.

## Entorno científico aislado

```powershell
py -3.12 -m venv .venv_science
.\.venv_science\Scripts\python.exe -m pip install -r sp06_crisp/science/research.requirements.txt -c sp06_crisp/science/dependencies.lock.txt
.\.venv_science\Scripts\python.exe -m pip check
.\.venv_science\Scripts\python.exe -m unittest discover -s sp06_crisp -p "test_*.py" -v
```

La lista científica fija versiones de sus bibliotecas. No contiene todas las dependencias visuales de Streamlit; no usarla sola para abrir la web. La lista web tiene rangos y su resolución no equivale automáticamente al entorno congelado. No actualizar bibliotecas dentro de una réplica sin registrar el nuevo entorno. Guardar python --version y pip freeze como evidencia junto al resultado.

## Aplicación histórica y base de datos

Para la app original: python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501. PostgreSQL es opcional para ese flujo, no es requisito del motor científico ni del guardado de runs/. Si se necesita, crear una base separada, revisar schema.sql y aplicar psql -d p06 -v ON_ERROR_STOP=1 -f schema.sql. Configurar DATABASE_URL mediante secretos y permisos mínimos. No copiar las rutas personales del README como si fueran una instalación universal.

## Verificación de instalación

pip check debe finalizar sin incompatibilidades. La web debe mostrar el dataset y Documentación sin importar un CSV. El panel público tiene 440 filas, 20 países y 2000–2021. Ejecutar las pruebas antes de una corrida de estudio. Una instalación válida no demuestra precisión predictiva ni certifica capacidad para una cantidad de usuarios.
