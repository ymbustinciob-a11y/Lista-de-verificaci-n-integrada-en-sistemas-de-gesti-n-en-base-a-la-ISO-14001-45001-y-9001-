"""
Datos de la lista de verificación integrada ISO 9001 / ISO 14001 / ISO 45001.

Las tres normas comparten la Estructura de Alto Nivel (Anexo SL), por lo que las
cláusulas 4 a 10 se pueden auditar de forma integrada. Las preguntas están
redactadas como preguntas de auditoría (parafraseadas); no sustituyen el texto
oficial de las normas.

Código de normas:  Q = ISO 9001  |  E = ISO 14001  |  S = ISO 45001
"""

STANDARDS = {
    "Q": "ISO 9001 (Calidad)",
    "E": "ISO 14001 (Ambiental)",
    "S": "ISO 45001 (SST)",
}

STANDARD_ICONS = {"Q": "🔵 9001", "E": "🟢 14001", "S": "🟠 45001"}

CLAUSES = {
    4: "Contexto de la organización",
    5: "Liderazgo y participación",
    6: "Planificación",
    7: "Apoyo",
    8: "Operación",
    9: "Evaluación del desempeño",
    10: "Mejora",
}

ESTADOS = [
    "Sin evaluar",
    "Cumple",
    "Cumple parcialmente",
    "No cumple",
    "No aplica",
]

# Puntaje: "Sin evaluar" y "No aplica" no entran al cálculo del porcentaje.
PUNTAJE = {"Cumple": 1.0, "Cumple parcialmente": 0.5, "No cumple": 0.0}

# (referencia, título, pregunta de auditoría, normas, evidencia sugerida)
_RAW = [
    # ───────────────────────── 4. CONTEXTO ─────────────────────────
    ("4.1", "Comprensión de la organización y su contexto",
     "¿Se han determinado las cuestiones internas y externas pertinentes para el propósito y la dirección estratégica "
     "del sistema (incluyendo, cuando aplique, el cambio climático) y se les da seguimiento y revisión?",
     "QES", "Análisis FODA/PESTEL, matriz de contexto, actas de revisión."),
    ("4.1", "Condiciones ambientales y de SST en el contexto",
     "¿El análisis de contexto considera las condiciones ambientales (clima, calidad del aire, recursos naturales) "
     "y las condiciones que afectan la seguridad y salud de las personas?",
     "ES", "Análisis de contexto ambiental y de SST."),
    ("4.2", "Necesidades y expectativas de las partes interesadas",
     "¿Se han identificado las partes interesadas pertinentes y sus requisitos (incluyendo cuáles se convierten en "
     "requisitos legales u otros requisitos) y se revisan periódicamente?",
     "QES", "Matriz de partes interesadas."),
    ("4.2", "Trabajadores como parte interesada",
     "¿Se han determinado las necesidades y expectativas de los trabajadores y de otras personas que trabajan "
     "bajo el control de la organización?",
     "S", "Encuestas, actas del comité de SST, matriz de partes interesadas."),
    ("4.3", "Alcance del sistema de gestión",
     "¿El alcance está definido, documentado y disponible, e indica productos/servicios, actividades, instalaciones, "
     "límites físicos y organizativos y las normas que aplica?",
     "QES", "Documento de alcance; justificación de exclusiones (9001)."),
    ("4.4", "Sistema de gestión y sus procesos",
     "¿Se han determinado los procesos necesarios, su secuencia e interacción (mapa de procesos) con entradas, "
     "salidas, responsables, criterios, indicadores y riesgos asociados?",
     "QES", "Mapa de procesos, fichas/caracterizaciones de proceso."),
    ("4.4", "Integración de los sistemas",
     "¿La organización ha definido qué elementos integra (política, objetivos, documentos, auditorías, revisión por "
     "la dirección, gestión de riesgos y de acciones correctivas) y cómo evita duplicar esfuerzos?",
     "QES", "Manual del sistema integrado, matriz de correlación de normas."),

    # ───────────────────────── 5. LIDERAZGO ─────────────────────────
    ("5.1", "Liderazgo y compromiso de la alta dirección",
     "¿La alta dirección demuestra liderazgo: asume la rendición de cuentas de la eficacia del sistema, asegura "
     "recursos, integra los requisitos en los procesos del negocio y promueve la mejora?",
     "QES", "Actas de revisión, asignación de presupuesto, comunicados, entrevistas."),
    ("5.1", "Enfoque al cliente",
     "¿La dirección asegura que se determinan y cumplen los requisitos del cliente y los legales aplicables, y que "
     "se consideran los riesgos que afectan la conformidad y la satisfacción del cliente?",
     "Q", "Análisis de requisitos del cliente, indicadores de satisfacción."),
    ("5.1", "Cultura de protección ambiental y de SST",
     "¿La dirección promueve una cultura que apoya los resultados previstos del sistema ambiental y de SST y protege "
     "a los trabajadores frente a represalias por reportar incidentes, peligros o riesgos?",
     "ES", "Política de no represalias, campañas, encuestas de clima de seguridad."),
    ("5.2", "Política",
     "¿Existe una política (o políticas integradas) apropiada al propósito y contexto, que ofrezca un marco para los "
     "objetivos y incluya los compromisos de cumplir requisitos y de mejora continua?",
     "QES", "Política firmada y vigente."),
    ("5.2", "Compromisos específicos de la política",
     "¿La política incluye los compromisos específicos: satisfacción de requisitos aplicables (calidad), protección "
     "del medio ambiente y prevención de la contaminación (ambiental), y condiciones de trabajo seguras y saludables, "
     "eliminación de peligros y reducción de riesgos y consulta y participación (SST)?",
     "QES", "Texto de la política contrastado con cada norma."),
    ("5.2", "Comunicación y disponibilidad de la política",
     "¿La política está documentada, comunicada y comprendida dentro de la organización y disponible para las partes "
     "interesadas pertinentes?",
     "QES", "Carteleras, inducción, sitio web, entrevistas al personal."),
    ("5.3", "Roles, responsabilidades y autoridades",
     "¿Se han asignado y comunicado las responsabilidades y autoridades para asegurar la conformidad, informar el "
     "desempeño a la alta dirección y mantener la integridad del sistema ante cambios?",
     "QES", "Organigrama, perfiles de cargo, designación de representante de la dirección."),
    ("5.4", "Consulta y participación de los trabajadores",
     "¿Existen procesos de consulta y participación de los trabajadores (incluidos los no directivos) en la "
     "identificación de peligros, controles, investigación de incidentes, objetivos y cambios, con tiempo y "
     "recursos para ello?",
     "S", "Comité paritario/de SST, actas, registros de consulta."),

    # ───────────────────────── 6. PLANIFICACIÓN ─────────────────────────
    ("6.1", "Riesgos y oportunidades",
     "¿Se han determinado los riesgos y oportunidades relacionados con el contexto, las partes interesadas y el "
     "alcance, y se han planificado acciones para abordarlos y evaluar su eficacia?",
     "QES", "Matriz de riesgos y oportunidades, planes de tratamiento."),
    ("6.1.2", "Aspectos ambientales e impactos",
     "¿Se identifican los aspectos ambientales de actividades, productos y servicios (condiciones normales, anormales "
     "y de emergencia) con perspectiva de ciclo de vida, y se determinan los significativos con criterios definidos?",
     "E", "Matriz de aspectos e impactos, criterios de significancia."),
    ("6.1.2", "Identificación de peligros y evaluación de riesgos de SST",
     "¿Existe un proceso continuo y proactivo de identificación de peligros y evaluación de riesgos que contemple "
     "actividades rutinarias y no rutinarias, personas con acceso al lugar, contratistas, cambios y emergencias?",
     "S", "Matriz IPERC/IPER, metodología documentada."),
    ("6.1.2", "Evaluación de oportunidades y otros riesgos de SST",
     "¿Se evalúan las oportunidades para mejorar el desempeño de SST y adaptar el trabajo a los trabajadores, así "
     "como otros riesgos para el sistema?",
     "S", "Registros de evaluación de oportunidades."),
    ("6.1.3", "Requisitos legales y otros requisitos",
     "¿Se determinan, tienen acceso y se mantienen actualizados los requisitos legales y otros requisitos que la "
     "organización suscribe, y se determina cómo aplican a la organización?",
     "ES", "Matriz legal con fecha de actualización y responsable."),
    ("6.1.4", "Planificación de acciones",
     "¿Se planifican acciones para abordar aspectos significativos, riesgos y oportunidades, requisitos legales y "
     "preparación ante emergencias, integrándolas en los procesos del sistema?",
     "ES", "Planes de acción, programas de gestión ambiental y de SST."),
    ("6.2", "Objetivos y planificación para lograrlos",
     "¿Existen objetivos medibles, coherentes con la política y con los requisitos aplicables, con plan que defina "
     "qué se hará, recursos, responsable, plazo y forma de evaluar resultados?",
     "QES", "Tablero de objetivos, planes, indicadores."),
    ("6.3", "Planificación de los cambios",
     "¿Los cambios al sistema (y los temporales o permanentes en procesos, instalaciones, equipos o personal) se "
     "planifican considerando su propósito, consecuencias, recursos y responsabilidades?",
     "QES", "Procedimiento de gestión del cambio, registros de evaluación de cambios."),

    # ───────────────────────── 7. APOYO ─────────────────────────
    ("7.1", "Recursos",
     "¿Se han determinado y proporcionado los recursos necesarios (personas, infraestructura, ambiente de trabajo, "
     "conocimiento) para establecer, mantener y mejorar el sistema?",
     "QES", "Presupuesto, plan de inversión, plan de mantenimiento."),
    ("7.1.3", "Infraestructura y ambiente para la operación de los procesos",
     "¿La infraestructura y el ambiente (factores físicos, sociales y psicológicos) son adecuados para lograr la "
     "conformidad de productos y servicios?",
     "Q", "Plan de mantenimiento, evaluación de ambiente de trabajo."),
    ("7.1.5", "Recursos de seguimiento y medición",
     "¿Los equipos de seguimiento y medición son adecuados, están calibrados o verificados, con trazabilidad, "
     "protegidos de ajustes que invaliden resultados, y se evalúa el efecto de lecturas erróneas?",
     "QES", "Plan y certificados de calibración, hojas de vida de equipos."),
    ("7.1.6", "Conocimientos de la organización",
     "¿Se han determinado y mantienen los conocimientos necesarios para operar los procesos y lograr la conformidad, "
     "y se gestiona su actualización ante cambios o lecciones aprendidas?",
     "Q", "Gestión del conocimiento, lecciones aprendidas, bases de datos."),
    ("7.2", "Competencia",
     "¿Se determina la competencia necesaria (incluida la que afecta el desempeño ambiental y de SST), se asegura "
     "mediante educación, formación o experiencia, y se conservan evidencias?",
     "QES", "Perfiles, matriz de competencias, plan de capacitación, registros."),
    ("7.3", "Toma de conciencia",
     "¿El personal conoce la política, los objetivos, su contribución a la eficacia, las implicaciones de no cumplir, "
     "y (según aplique) los aspectos ambientales significativos, los peligros y riesgos y su derecho a alejarse de "
     "situaciones de peligro grave e inminente?",
     "QES", "Inducción, charlas, evaluación de conocimiento, entrevistas."),
    ("7.4", "Comunicación",
     "¿Está definido qué, cuándo, a quién, cómo y quién comunica, tanto de forma interna como externa, incluyendo "
     "la respuesta a comunicaciones de partes interesadas?",
     "QES", "Matriz/plan de comunicaciones, registros de quejas y respuestas."),
    ("7.5", "Información documentada",
     "¿La información documentada requerida por la norma y por la organización se crea, identifica, aprueba, "
     "distribuye, protege, conserva y se controlan sus cambios y su obsolescencia?",
     "QES", "Listado maestro de documentos y registros, control de versiones."),

    # ───────────────────────── 8. OPERACIÓN ─────────────────────────
    ("8.1", "Planificación y control operacional",
     "¿Se planifican, implementan y controlan los procesos necesarios, estableciendo criterios operacionales, "
     "controlando los cambios planificados y revisando consecuencias de cambios no previstos?",
     "QES", "Procedimientos, instrucciones, planes de control, registros operativos."),
    ("8.1", "Eliminación de peligros y jerarquía de controles",
     "¿Se aplica la jerarquía de controles (eliminar, sustituir, controles de ingeniería, administrativos, EPP) para "
     "reducir los riesgos de SST y se gestionan los cambios que afectan la seguridad?",
     "S", "Evaluación de controles, permisos de trabajo, procedimientos seguros."),
    ("8.1", "Perspectiva de ciclo de vida y control ambiental",
     "¿Se controlan los aspectos ambientales a lo largo del ciclo de vida (diseño, compras, producción, transporte, "
     "uso, disposición final) y se comunican los requisitos ambientales a proveedores y contratistas?",
     "E", "Criterios ambientales de compras, gestión de residuos, hojas de seguridad."),
    ("8.1.4", "Compras, contratistas y tercerización (SST)",
     "¿Se coordinan los procesos de compra con contratistas, se evalúan sus peligros y se controlan las actividades "
     "tercerizadas y la contratación externa en SST?",
     "S", "Evaluación de contratistas, requisitos de SST en contratos, inducciones."),
    ("8.2", "Requisitos para productos y servicios",
     "¿Se comunica eficazmente con los clientes, se determinan y revisan los requisitos de productos y servicios "
     "antes del compromiso de suministro y se conservan registros de los cambios?",
     "Q", "Cotizaciones, contratos, órdenes de venta, revisión de pedidos."),
    ("8.3", "Diseño y desarrollo",
     "¿Cuando se diseña o desarrolla, se planifican las etapas, entradas, controles, revisiones, verificaciones, "
     "validaciones, salidas y cambios, conservando la información documentada?",
     "Q", "Planes de diseño, revisiones, verificaciones y validaciones. (Marcar 'No aplica' si se excluye.)"),
    ("8.4", "Control de procesos, productos y servicios externos",
     "¿Se evalúa, selecciona, controla y reevalúa a los proveedores externos según su impacto, y se comunican "
     "claramente los requisitos de lo que se les compra?",
     "Q", "Evaluación de proveedores, órdenes de compra, inspecciones de recepción."),
    ("8.5.1", "Producción y provisión del servicio",
     "¿Se controla la producción y provisión del servicio con información documentada, equipos adecuados, "
     "seguimiento, personal competente, validación de procesos especiales y prevención del error humano?",
     "Q", "Hojas de proceso, registros de producción, validación de procesos."),
    ("8.5.2", "Identificación y trazabilidad",
     "¿Las salidas se identifican, y cuando la trazabilidad es un requisito se controla y registra una "
     "identificación única?",
     "Q", "Etiquetado, registros de lote/serie."),
    ("8.5.3", "Propiedad perteneciente a clientes o proveedores externos",
     "¿Se identifica, verifica, protege y salvaguarda la propiedad del cliente o proveedor, informando en caso de "
     "pérdida, daño o inadecuación?",
     "Q", "Registros de recepción y custodia de bienes de terceros."),
    ("8.5.4", "Preservación y actividades posteriores a la entrega",
     "¿Se preservan las salidas (identificación, manipulación, embalaje, almacenamiento, protección) y se cumplen "
     "los requisitos posteriores a la entrega (garantía, mantenimiento, servicio postventa)?",
     "Q", "Procedimientos de almacenamiento, registros de postventa."),
    ("8.5.6", "Control de los cambios en producción",
     "¿Se revisan y controlan los cambios en la producción o provisión del servicio para asegurar la conformidad "
     "continua, registrando quién autorizó y qué acciones se derivaron?",
     "Q", "Solicitudes y aprobaciones de cambio."),
    ("8.6", "Liberación de productos y servicios",
     "¿Se implementan las verificaciones planificadas antes de liberar productos o servicios, con evidencia de la "
     "conformidad y de la persona que autoriza la liberación?",
     "Q", "Inspección final, certificados de calidad, registros de liberación."),
    ("8.7", "Control de salidas no conformes",
     "¿Las salidas no conformes se identifican y controlan para evitar su uso o entrega no intencionados, se "
     "tratan (corrección, segregación, devolución, concesión) y se conservan los registros?",
     "Q", "Reportes de no conformidad de producto, concesiones."),
    ("8.2", "Preparación y respuesta ante emergencias",
     "¿Se han identificado las situaciones de emergencia potenciales (ambientales y de SST), existen planes de "
     "respuesta, primeros auxilios, simulacros periódicos, comunicación a partes interesadas y revisión tras "
     "emergencias o simulacros?",
     "ES", "Plan de emergencias, brigadas, registros de simulacros, informes post-evento."),

    # ───────────────────────── 9. EVALUACIÓN ─────────────────────────
    ("9.1.1", "Seguimiento, medición, análisis y evaluación",
     "¿Se ha determinado qué, cómo y cuándo medir y analizar (incluido el desempeño ambiental, de SST y de calidad), "
     "con métodos válidos y se conservan los resultados como evidencia?",
     "QES", "Tablero de indicadores, mediciones ambientales y de higiene, informes."),
    ("9.1.2", "Satisfacción del cliente",
     "¿Se hace seguimiento de la percepción del cliente sobre el grado de cumplimiento de sus necesidades y "
     "expectativas, y se determinan los métodos para obtener y usar esa información?",
     "Q", "Encuestas, quejas, felicitaciones, análisis de resultados."),
    ("9.1.2", "Evaluación del cumplimiento legal",
     "¿Se evalúa periódicamente el cumplimiento de los requisitos legales y otros requisitos, con frecuencia "
     "definida, se toman acciones si hay desvíos y se conservan los resultados?",
     "ES", "Informes de evaluación de cumplimiento legal, auditorías legales."),
    ("9.1.3", "Análisis y evaluación de datos",
     "¿Se analizan los datos para evaluar conformidad, satisfacción del cliente, desempeño del sistema, eficacia "
     "de la planificación y de las acciones sobre riesgos, desempeño de proveedores y necesidad de mejora?",
     "Q", "Informes de análisis de datos, revisión de tendencias."),
    ("9.2", "Auditoría interna",
     "¿Existe un programa de auditorías internas que considere importancia de procesos y resultados previos, con "
     "criterios y alcance definidos, auditores objetivos e imparciales, informes a la dirección y seguimiento de "
     "las acciones?",
     "QES", "Programa anual, planes e informes de auditoría, competencia de auditores."),
    ("9.3", "Revisión por la dirección",
     "¿La alta dirección revisa el sistema a intervalos planificados, incluyendo estado de acciones previas, "
     "cambios en el contexto, desempeño, cumplimiento legal, auditorías, riesgos y oportunidades, y emite decisiones "
     "sobre mejora, necesidades de recursos y cambios al sistema?",
     "QES", "Actas de revisión con entradas y salidas, plan de seguimiento."),

    # ───────────────────────── 10. MEJORA ─────────────────────────
    ("10.1", "Generalidades de la mejora",
     "¿Se determinan y seleccionan oportunidades de mejora para cumplir los requisitos y mejorar la satisfacción "
     "del cliente, el desempeño ambiental y el desempeño de SST?",
     "QES", "Proyectos de mejora, iniciativas, resultados."),
    ("10.2", "No conformidades y acciones correctivas",
     "¿Ante una no conformidad se reacciona, se controla y corrige, se analizan las causas raíz, se evalúa si "
     "existen casos similares, se implementan acciones, se verifica su eficacia y se actualizan riesgos y el sistema "
     "si es necesario?",
     "QES", "Registros de NC, análisis de causa raíz, verificación de eficacia."),
    ("10.2", "Incidentes y accidentes",
     "¿Se investigan los incidentes y accidentes de trabajo con participación de los trabajadores, determinando "
     "causas, acciones correctivas, eficacia y comunicación de resultados?",
     "S", "Informes de investigación, estadísticas de accidentabilidad."),
    ("10.3", "Mejora continua",
     "¿La organización mejora de forma continua la idoneidad, adecuación y eficacia del sistema, y el desempeño "
     "ambiental y de SST, usando resultados del análisis y la revisión por la dirección?",
     "QES", "Tendencias de indicadores, planes de mejora, resultados de revisión."),
]


def _build_items():
    items = []
    for n, (ref, title, question, stds, evidence) in enumerate(_RAW, start=1):
        items.append(
            {
                "id": f"I{n:03d}",
                "clause": int(ref.split(".")[0]),
                "ref": ref,
                "title": title,
                "question": question,
                "stds": stds,
                "evidence": evidence,
                "common": len(stds) == 3,
            }
        )
    return items


ITEMS = _build_items()
