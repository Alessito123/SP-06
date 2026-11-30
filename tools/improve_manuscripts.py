"""Editorial update of author-supplied manuscripts; never fits or selects a model.

Usage: python tools/improve_manuscripts.py --spanish SOURCE --english SOURCE
"""
import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re

from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"docs/entregables"

ES={
2:'Título corto: Pronóstico latinoamericano de mortalidad prematura',
6:'Contribuciones de autoría: ambos autores participaron en la concepción del estudio, el análisis y la interpretación de datos, la redacción y la revisión crítica del manuscrito. La asignación de funciones CRediT se consignará en la declaración de autoría correspondiente.',
7:'Financiamiento: el estudio no recibió financiamiento.',
8:'Conflictos de intereses: los autores declaran no tener conflictos de intereses.',
14:'Objetivos. Comparar pronósticos nacionales a un año de mortalidad prematura por enfermedades no transmisibles y examinar reproducibilidad e incertidumbre. Materiales y métodos. Estudio ecológico retrospectivo de 440 observaciones de 20 países latinoamericanos, 2000–2021. Se evaluaron 65 configuraciones de once métodos mediante seis orígenes temporales expansivos de 2013–2018, con optimización interna y persistencia como referente. Se examinaron selección múltiple, dependencia temporal y calibración. Una extensión retrospectiva OMS 2022–2023 empleó parámetros congelados en 19 países. Resultados. Ridge con cinco rezagos, diferencias y 60 ensayos obtuvo el menor MAE exploratorio: 0,3076 puntos porcentuales (pp), frente a 0,3167 pp de persistencia; diferencia −0,0091 pp (IC95 %: −0,0265 a 0,0066). En la extensión, los MAE fueron 0,6249 y 0,6316 pp; diferencia −0,0067 pp (IC95 %: −0,0399 a 0,0279). La cobertura agrupada de persistencia fue 60 % en 2020 y 55 % en 2021, frente al 90 % nominal. Las bandas 0–100 % fueron no informativas. Se reprodujeron 7800 predicciones desde parámetros archivados. Conclusiones. Las diferencias pequeñas e inciertas no demostraron superioridad frente a persistencia. La contribución del sistema reside en la trazabilidad y evaluación temporal; se requiere validación prospectiva con versiones de fuente disponibles al emitir los pronósticos.',
15:'Palabras clave: Enfermedades no Transmisibles; Mortalidad; Aprendizaje Automático; Predicción.',
20:'Motivación. Determinar si modelos ajustables mejoran el pronóstico de mortalidad frente al último valor observado. Principales hallazgos. La menor diferencia de error fue pequeña e incierta; la extensión retrospectiva mantuvo esa incertidumbre. Algunas bandas abarcaron todo el soporte y no fueron informativas. Implicancias. La vigilancia poblacional debe exigir comparadores simples, informar cobertura junto con ancho y evaluar con versiones de datos disponibles al emitir el pronóstico antes de considerar un uso operativo.',
22:'La mortalidad prematura por enfermedades no transmisibles (ENT) refleja pérdidas de vida relacionadas con exposición a riesgos, prevención y acceso a atención. El indicador 3.4.1 de los Objetivos de Desarrollo Sostenible mide la probabilidad de morir entre los 30 años y antes de cumplir 70 por enfermedades cardiovasculares, cáncer, diabetes o enfermedades respiratorias crónicas. Se expresa como porcentaje y se estima mediante tasas específicas por edad y tablas de vida bajo el supuesto de ausencia de otras causas de muerte. No equivale a una tasa por 100 000 habitantes ni al riesgo clínico individual (1,2).',
23:'Anticipar la trayectoria de este indicador permite examinar el progreso hacia metas de prevención e identificar desviaciones que merezcan investigar la calidad del dato o posibles cambios epidemiológicos. En América Latina, las comparaciones deben reconocer heterogeneidad en los sistemas de registro, la exposición a riesgos y el acceso a atención. Un pronóstico nacional resume esa trayectoria, pero no identifica por sí mismo una intervención eficaz ni cuantifica sus efectos causales (1–3).',
24:'La vigilancia requiere considerar trayectorias heterogéneas. NCD Countdown 2030 documentó diferencias internacionales en el progreso de la mortalidad por ENT mediante una probabilidad entre el nacimiento y los 80 años, distinta del desenlace analizado aquí (3). En Brasil, las proyecciones de mortalidad prematura y los análisis por unidades federativas muestran que la tendencia nacional puede coexistir con desigualdades territoriales (4,5). Estos antecedentes justifican examinar conjuntamente error promedio, estabilidad por país y variación entre periodos.',
25:'Las herramientas estadísticas y el aprendizaje automático extrapolan información histórica con supuestos distintos. Las proyecciones brasileñas recientes utilizaron tendencias y el método de Holt, mientras un estudio de Bogotá empleó aprendizaje automático para clasificar mortalidad cardiocerebrovascular con un umbral de 75 años (5,6). Sus escalas, poblaciones, horizontes y métricas difieren; estos antecedentes no permiten inferir directamente qué algoritmo pronostica mejor, a un año, el indicador nacional compuesto de 30–70 años en varios países latinoamericanos.',
26:'Las fuentes internacionales permiten comparar trayectorias, pero los trabajos revisados no establecen si una mejora de aprendizaje automático frente a persistencia es reproducible y epidemiológicamente relevante en este panel nacional. Resolverlo exige considerar selección de configuraciones, dependencia temporal y geográfica, incertidumbre predictiva y cambios de fuente. Un ranking favorable puede aumentar la complejidad sin aportar información útil para vigilancia. SP-06 aborda esta incertidumbre mediante comparaciones trazables sobre las mismas celdas, evaluación temporal y una extensión con parámetros congelados. Su contribución metodológica es acotada: la revisión dirigida no es exhaustiva ni demuestra ausencia de otros estudios.',
27:'El objetivo general fue comparar el pronóstico anual de mortalidad prematura por ENT en 20 países de América Latina. Los objetivos específicos fueron contrastar once métodos con persistencia, explorar formulaciones de variables y objetivo, describir estabilidad e incertidumbre y verificar la reconstrucción técnica de resultados. La separación entre ajuste y evaluación responde a la estructura de los datos (7). Se adaptaron principios de reporte y análisis de sesgo de TRIPOD+AI y PROBAST+AI sin atribuir al estudio ecológico una validación clínica individual (8,9).',
30:'Se realizó un estudio ecológico retrospectivo con un panel anual de World Development Indicators (WDI), indicador SH.DYN.NCOM.ZS: 20 países, ambos sexos y 440 observaciones de 2000–2021. Se incluyeron Argentina, Bolivia, Brasil, Chile, Colombia, Costa Rica, Cuba, República Dominicana, Ecuador, El Salvador, Guatemala, Haití, Honduras, México, Nicaragua, Panamá, Paraguay, Perú, Uruguay y Venezuela. Se verificaron unicidad país-año, calendario, valores faltantes y soporte 0–100 %. La Tabla 1 y la Figura 1 delimitan los análisis.',
32:'Para el país c y año objetivo t se construyeron rezagos exclusivamente anteriores al objetivo (ecuación 1). Se compararon tres y cinco rezagos y un conjunto ampliado con diferencia previa, cambio relativo, media, pendiente, volatilidad y distancia a la tendencia. La elegibilidad común exigió cinco años consecutivos; por ello los objetivos comenzaron en 2005 incluso al usar tres rezagos.',
43:'El análisis exploratorio incluyó seis años externos, 2013–2018. En cada t se ajustó con objetivos desde 2005 hasta t−1 para los 20 países y se evaluaron 20 observaciones del año t, con 120 celdas por configuración. Los tres orígenes internos fueron t−3, t−2 y t−1; cada ajuste interno usó solo objetivos anteriores a su validación. Optuna minimizó el MAE interno medio en puntos porcentuales (10), con semilla 606, TPESampler con diez ensayos iniciales y NopPruner. Este procedimiento se mantuvo separado del protocolo geográfico histórico de cinco folds externos y tres internos por país, cuyo objetivo era MAE logarítmico. La Figura S1 identifica los cortes exactos.',
44:'Se completaron presupuestos de 10, 30 y 60 ensayos para Ridge, Elastic Net e HistGradientBoosting. Random Forest, XGBoost y CatBoost completaron solo diez ensayos por búsqueda. En total hubo 65 configuraciones y 11 160 ensayos. Diez ensayos cubren la fase inicial aleatoria de TPE y no acreditan convergencia adaptativa. Los presupuestos de 30 y 60 de esos tres árboles permanecen pendientes por alcance; se excluyeron ejecuciones parciales del ranking. Una comparación posterior armonizó tres rezagos, diferencias y diez ensayos y conserva carácter exploratorio.',
53:'Se calcularon MASE con escala histórica de diferencias absolutas por país y origen, proporción de países con menor MAE y tiempos registrados. Los IC95 % percentiles se estimaron remuestreando 20 trayectorias nacionales completas con 5000 réplicas. Una sensibilidad simultánea para 65 configuraciones remuestreó países y bloques de uno, dos y tres años y utilizó la máxima desviación absoluta. Ambos análisis condicionaron a las predicciones archivadas y no repitieron todo el proceso de selección. Se describieron errores por país y año. No se predefinió un umbral de diferencia clínica o epidemiológicamente relevante.',
57:'La versión auditada se fijó en el commit 56c31dff521ec31aff92231544ac4736dacdd381. Se conservó evidencia de un clon limpio de Windows con Python 3.12.9 y dependencias congeladas, con reconstrucción desde parámetros de 65 configuraciones y 7800 predicciones. Las pruebas verificaron fechas, unidades, fuga temporal, persistencia, recuperación y repetición entre procesos; incluyeron una búsqueda breve y la extensión OMS sin conexión. No se repitieron los 11 160 ensayos originales completos. Se utilizaron estimaciones públicas agregadas.',
62:'La reproducción archivada regeneró las 7800 predicciones con diferencia absoluta máxima igual a cero, dentro de una tolerancia de 10⁻⁸. El registro final de integración documentó 13 pruebas aprobadas. Estas verificaciones acreditan reconstrucción técnica en el entorno auditado, no una nueva evaluación prospectiva. Permanecen pendientes la repetición integral de las búsquedas y la portabilidad a otros sistemas.',
64:'El hallazgo principal fue una diferencia pequeña e incierta frente a persistencia. Su magnitud, cercana a una centésima de punto porcentual, no permite afirmar superioridad ni atribuir muertes evitadas. Un MAE de aproximadamente 0,31 pp describe desviaciones frente al indicador nacional compuesto: no mide exactitud individual ni impacto sanitario. Una mayor complejidad solo se justificaría si la diferencia fuera reproducible, estable y relevante para una decisión previamente especificada.',
66:'En series anuales con cambios moderados, el último valor observado representa bien el nivel actual. Persistencia retiene esa información sin ajustar numerosos parámetros; predecir diferencias concentra el modelo en cambios anuales. El ajuste de niveles puede dedicar capacidad a diferencias estructurales entre países. Esta interpretación es compatible con el diseño, pero las ablaciones no demuestran que una característica cause el resultado. Pendientes y promedios históricos tampoco identifican mecanismos de enfermedad ni efectos de intervenciones.',
67:'Para Perú, el estudio respalda exigir un comparador local antes de aplicar un ranking regional. En los seis años evaluados, Ridge tuvo MAE 0,4203 pp y persistencia 0,4167 pp, diferencia +0,0036 pp; la comparación agregada no aporta evidencia clínica individual. Perú quedó fuera del análisis principal OMS por inspección previa de sus resultados. Por tanto, estos análisis no demuestran una mejora predictiva nacional. Las instituciones sanitarias deberían conservar referentes simples, registrar fechas de disponibilidad y evaluar estabilidad territorial antes de considerar sistemas de vigilancia.',
68:'Los árboles pueden captar interacciones y relaciones no lineales, pero el panel y los pocos años de evaluación limitan la información para estimarlas. Random Forest, XGBoost y CatBoost dispusieron solo de diez ensayos iniciales. Los resultados comparan implementaciones y presupuestos concretos, no el límite de capacidad de cada familia. La comparación armonizada hace visible esa asimetría, pero continúa siendo posterior a la exploración. La sensibilidad de selección múltiple es condicional; elegir el mínimo entre 65 configuraciones conserva optimismo.',
70:'La baja cobertura en 2020–2021 evidencia una limitación de las bandas retrospectivas. La pandemia y las revisiones de estimación podrían contribuir, pero no se estableció una descomposición causal. Una banda 0–100 % acepta cualquier probabilidad válida: su cobertura perfecta no es informativa. Con pocos años, la corrección del rango conformal expone falta de información y no aporta una solución operativa bajo dependencia. La calibración adaptativa constituye una línea futura que requiere evaluación predefinida e historial suficiente (11).',
76:'En este panel latinoamericano, Ridge obtuvo el menor MAE exploratorio con cinco rezagos y diferencias, pero la ganancia frente a persistencia fue pequeña y sus intervalos incluyeron ausencia de ventaja. La extensión retrospectiva OMS con parámetros congelados mantuvo esa incertidumbre. Comparar modelos complejos con referentes sencillos evitó atribuir superioridad únicamente al ranking. La validación temporal, las huellas de datos y la reconstrucción de predicciones fortalecen la transparencia del estudio sin convertirlo en validación prospectiva.',
77:'La cobertura limitada de algunas bandas y la falta de información que origina intervalos 0–100 % impiden recomendar su uso operativo. El sistema puede apoyar investigación reproducible y evaluación de métodos de vigilancia poblacional. Las decisiones sanitarias requieren datos actuales, incertidumbre calibrada y diferencias útiles y estables. Estos resultados no respaldan decisiones clínicas individuales ni garantizan precisión futura.'
}


def replace(p,text,cite=False):
    props=deepcopy(p.runs[0]._r.rPr) if p.runs and p.runs[0]._r.rPr is not None else None
    for child in list(p._p):
        if child.tag!=qn('w:pPr'):p._p.remove(child)
    pieces=re.split(r'(\((?:[1-9]|10|11)(?:[–,-](?:[1-9]|10|11))*\))',text) if cite else [text]
    for piece in pieces:
        if not piece:continue
        r=p.add_run(piece)
        if props is not None:r._r.insert(0,deepcopy(props))
        r.font.name='Arial';r.font.size=Pt(10)
        r.font.superscript=bool(cite and re.fullmatch(r'\((?:[1-9]|10|11)(?:[–,-](?:[1-9]|10|11))*\)',piece))


def insert_before(paragraph,text,heading=False):
    from docx.text.paragraph import Paragraph
    el=OxmlElement('w:p');paragraph._p.addprevious(el)
    p=Paragraph(el,paragraph._parent);p.add_run(text)
    if heading:p.style='Heading 2'
    return p


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--spanish',type=Path,required=True);parser.add_argument('--english',type=Path,required=True);parser.add_argument('--english-text',type=Path,help='Reviewed paragraph translations keyed to the Spanish source');a=parser.parse_args()
    es=Document(a.spanish);en=Document(a.english)
    assert len(es.paragraphs)>=110,'The Spanish source layout has changed; review paragraph mapping.'
    pristine=Document(ROOT/'editorial/rpmesp-20261123/SP06_Manuscrito_RPMESP_Listo_Para_Revision_Final.docx')
    equations=pristine.element.xpath('.//m:oMath')
    assert len(equations)==7
    for i,text in ES.items():replace(es.paragraphs[i],text,22<=i<=77)
    # Keep the ORCID field blank where the author has not supplied an identifier.
    replace(es.paragraphs[3],'Alexs Jhon Arribasplata Revilla¹, https://orcid.org/0009-0006-9147-478X; Jose Alberto Herrera Torres². ORCID: ____________________.')
    replace(es.paragraphs[79],'Las fuentes verificadas el 23 de noviembre de 2026 fueron WDI del Banco Mundial, SH.DYN.NCOM.ZS (https://data.worldbank.org/indicator/SH.DYN.NCOM.ZS), y OMS NCDMORT3070 (https://data.who.int/indicators/i/C540135/1F96863). El panel WDI archivado cubre 2000–2021; su fecha original de extracción no se acredita aquí. La extensión OMS conserva respuestas completas y fecha de edición del 15 de octubre de 2026. El repositorio https://github.com/Alessito123/SP-06, rama research/rpmesp-audit-20261123, commit 56c31dff521ec31aff92231544ac4736dacdd381, contiene datos, predicciones, manifiestos y scripts en sp06_crisp/science. El suplemento identifica archivos, huellas LF/CRLF, dependencias y comandos. Los diagramas y manuales del software están en docs/ y no modifican la evidencia científica congelada.')
    if a.english_text:
        reviewed=json.loads(a.english_text.read_text(encoding='utf8'))
        assert len(en.paragraphs)==106,'Review the English paragraph mapping before editing.'
        for number,text in reviewed.items():
            i=int(number)
            if i in [1,16,17,18]:continue
            position=i-(1 if 2<=i<=15 else 4 if i>=19 else 0)
            replace(en.paragraphs[position],text,22<=i<=77 and i!=41)
    abstract_en=next(p.text for p in en.paragraphs if p.text.startswith(('Objectives.', 'Objectives:')))
    replace(es.paragraphs[17],abstract_en)
    for doc,lang in [(es,'es'),(en,'en')]:
        # Copy the same audited mathematical definitions in both languages.
        current=doc.element.xpath('.//m:oMath');assert len(current)==7
        for old,new in zip(current,equations):old.getparent().replace(old,deepcopy(new))
        # Number the seven existing equations; no additional mathematical claims.
        math_p=[p for p in doc.paragraphs if p._p.xpath('.//m:oMath')]
        for n,p in enumerate(math_p,1):
            for r in list(p.runs):r._r.getparent().remove(r._r)
            p.add_run(f'    ({n})')
        results=next(p for p in doc.paragraphs if p.text==('Resultados' if lang=='es' else 'Results'))
        insert_before(results,'Implementación y trazabilidad del software' if lang=='es' else 'Software implementation and traceability',True)
        insert_before(results,('La interfaz Streamlit coordina la carga y visualización, mientras los módulos de preparación, entrenamiento, evaluación y persistencia mantienen responsabilidades separadas. El motor rolling-origin del artículo se ejecuta por consola y conserva su protocolo independiente del flujo geográfico de la web. La documentación técnica incorpora arquitectura, componentes, secuencias y estados, junto con procedimientos de instalación, uso, errores, pruebas, calidad y recuperación. Estos recursos describen la operación y facilitan inspección y mantenimiento; su incorporación no constituye evidencia de mejor precisión, capacidad concurrente o validación clínica.' if lang=='es' else 'The Streamlit interface coordinates data loading and visualization, while preparation, training, evaluation, and persistence modules retain separate responsibilities. The article’s rolling-origin engine runs through the command line under a protocol independent of the web application’s geographical workflow. Technical documentation includes architecture, components, sequences, and states, together with installation, user, error-handling, testing, quality, and recovery procedures. These resources support inspection and maintenance; their addition does not establish improved accuracy, concurrent capacity, or clinical validation.'))
        if lang=='en':
            for p in doc.paragraphs:
                if 'Jose Alberto Herrera Torres²' in p.text:replace(p,'Alexs Jhon Arribasplata Revilla¹, https://orcid.org/0009-0006-9147-478X; Jose Alberto Herrera Torres². ORCID: ____________________.')
        for s in doc.sections:
            s.top_margin=s.bottom_margin=s.left_margin=s.right_margin=Cm(2.5)
        for p in doc.paragraphs:
            p.paragraph_format.line_spacing=1.5
            for r in p.runs:
                r.font.name='Arial';r.font.size=Pt(10);r.font.color.rgb=RGBColor(0,0,0)
            # Preserve the numbered references; ordinary ARIMA parameters are not citations.
            if 'ARIMA(1,1,0)' in p.text:
                for r in p.runs:r.font.superscript=False
            if len(p.text)>250:
                for r in p.runs:r.bold=False
        for table in doc.tables:
            for i,row in enumerate(table.rows):
                pr=row._tr.get_or_add_trPr();pr.append(OxmlElement('w:cantSplit'))
                if i==0:pr.append(OxmlElement('w:tblHeader'))
                for cell in row.cells:
                    for p in cell.paragraphs:
                        p.paragraph_format.line_spacing=1.1
                        for r in p.runs:r.font.name='Arial';r.font.size=Pt(9)
        for p in doc.paragraphs:
            if re.match(r'^(Tabla|Table|Figura|Figure) [1-3]\. ',p.text):p.paragraph_format.page_break_before=True
            if p.text.startswith(('Nota.','Note.')):p.paragraph_format.keep_together=True
            if re.match(r'^(?:[1-9]|10|11)\. ',p.text):p.paragraph_format.keep_together=True
        for i,shape in enumerate(doc.inline_shapes):
            if i>0:
                old_width=shape.width
                shape.width=doc.sections[0].page_width-doc.sections[0].left_margin-doc.sections[0].right_margin
                shape.height=int(shape.height*shape.width/old_width)
        output=OUT/('SP06_Articulo_Mejorado_ES.docx' if lang=='es' else 'SP06_Article_Improved_EN.docx')
        doc.save(output)
    record={'date':'2026-11-30','spanish_source':a.spanish.name,'spanish_source_sha256':hashlib.sha256(a.spanish.read_bytes()).hexdigest(),'english_source':a.english.name,'english_source_sha256':hashlib.sha256(a.english.read_bytes()).hexdigest(),'scientific_reference':'56c31dff521ec31aff92231544ac4736dacdd381','tables':3,'figures':3,'equations':7,'references':11,'new_model_comparisons':False,'current_rpmesp_rules_certified':False,'editorial_pending':['True individual contributions and author forms','Institutional ethics determination','Originality and simultaneous-submission declarations','Jose ORCID if required','Current journal requirements'], 'changes':['Academic Spanish revision','Removed accidentally pasted conclusion paragraph','Audited native equations restored and numbered','Added software methods without claims of predictive gain','Three source URLs and repository restored','Blank Jose ORCID retained']}
    (ROOT/'docs/evidencia/manuscritos.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf8')
    print('Prepared Spanish and English manuscripts')


if __name__=='__main__':main()
