"""Read-only documentation browser; does not import or fit any research model."""
import json
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"


def document_path(relative: str) -> Path:
    """Resolve a catalog-owned path inside docs, rejecting traversal and symlinks outside."""
    path = (DOCS / relative).resolve()
    if not path.is_relative_to(DOCS.resolve()):
        raise ValueError("La ruta documental debe permanecer dentro de docs.")
    return path


def load_catalog() -> dict:
    """Load the versioned catalog, whose entries are checked by repository tests."""
    return json.loads(document_path("catalog.json").read_text(encoding="utf-8"))


def render() -> None:
    import streamlit as st

    st.title("Documentación y manuales de SP-06")
    st.caption("Arquitectura y operación del software. Los flujos históricos y la investigación RPMESP se documentan por separado.")
    try:
        catalog = load_catalog()
    except (OSError, ValueError) as error:
        st.error(f"No se pudo leer el catálogo documental: {error}")
        return
    manual_tab, diagram_tab, downloads = st.tabs(["Manuales", "Diagramas", "Word y evidencia"])
    with manual_tab:
        manuals = {entry["title"]: entry for entry in catalog["manuals"]}
        choice = st.selectbox("Manual", list(manuals), key="docs-manual")
        path = document_path(manuals[choice]["path"])
        st.markdown(path.read_text(encoding="utf-8"))
        st.download_button("Descargar manual Markdown", path.read_bytes(), path.name, "text/markdown")
    with diagram_tab:
        diagrams = {entry["title"]: entry for entry in catalog["diagrams"]}
        choice = st.selectbox("Diagrama", list(diagrams), key="docs-diagram")
        entry = diagrams[choice]
        st.image(str(document_path(entry["image"])), caption=entry["title"])
        st.write(entry["note"])
        for field, label, mime in [("source", "Mermaid editable", "text/plain"), ("svg", "SVG editable", "image/svg+xml"), ("image", "PNG", "image/png")]:
            path = document_path(entry[field])
            st.download_button(label, path.read_bytes(), path.name, mime, key=f"docs-{field}")
    with downloads:
        for filename, label in [("SP06_Diagramas_y_Manuales.docx", "Diagramas y manuales"),
                                ("SP06_Articulo_Mejorado_ES.docx", "Artículo en español"),
                                ("SP06_Article_Improved_EN.docx", "Artículo en inglés")]:
            path = document_path("entregables/" + filename)
            if path.exists():
                st.download_button(label, path.read_bytes(), filename,
                                   "application/vnd.openxmlformats-officedocument.wordprocessingml.document")
        st.info("Los Word no constituyen aprobación editorial o ética. Las verificaciones nuevas y sus límites están en docs/evidencia.")
        evidence = document_path("evidencia/VERIFICACION.md")
        if evidence.exists():
            st.markdown(evidence.read_text(encoding="utf-8"))
