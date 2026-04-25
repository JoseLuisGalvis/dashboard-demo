# ═══════════════════════════════════════════════════════
# kpis.py — Estructura completa de Pilares, OTIs y KPIs
# BNA KPI Dashboard 2026–2028
# ═══════════════════════════════════════════════════════

PERIODOS = ["Q1-2025", "Q2-2025", "Q3-2025", "Q4-2025", "Q1-2026"]

PILARES = [
    {
        "id": "software",
        "nombre": "Software",
        "subtitulo": "Motor de Entrega de Valor Acelerada por IA",
        "color": "#2e75b6",
        "color_bg": "#eef7fd",
        "otis": [
            {
                "id": "OTI01",
                "nombre": "Desarrollo Acelerado por IA",
                "kpis": [
                    {"id": "KPI-SW-01", "nombre": "Velocidad de Entrega (Time-to-Market)", "um": "% reducción lead time", "meta": 40, "meta_label": "≥ 40%", "fuente": "Azure DevOps / Jira", "responsable": "Ger. Desarrollo Software"},
                    {"id": "KPI-SW-02", "nombre": "Productividad por Desarrollador", "um": "Story Points/sprint", "meta": 38, "meta_label": "≥ +25% vs base", "fuente": "Jira Software", "responsable": "Ger. Desarrollo Software"},
                    {"id": "KPI-SW-03", "nombre": "Adopción Herramientas IA", "um": "%", "meta": 80, "meta_label": "≥ 80%", "fuente": "GitHub Copilot Telemetry", "responsable": "Ger. Transformación"},
                ],
            },
            {
                "id": "OTI02",
                "nombre": "Agentes de IA en el Ciclo de SW",
                "kpis": [
                    {"id": "KPI-SW-04", "nombre": "Lead Time End-to-End Automatizado", "um": "Días hábiles", "meta": None, "meta_label": "-50% vs base", "fuente": "Azure DevOps / Jira", "responsable": "Ger. Arquitectura"},
                    {"id": "KPI-SW-05", "nombre": "Ciclo de Desarrollo Automatizado", "um": "% etapas", "meta": 60, "meta_label": "≥ 60% año 2", "fuente": "Plataforma Agentes", "responsable": "Ger. Arquitectura"},
                ],
            },
            {
                "id": "OTI03",
                "nombre": "Calidad Continua Automatizada",
                "kpis": [
                    {"id": "KPI-SW-06", "nombre": "Tasa de Defectos en Producción", "um": "Defectos/KLOC", "meta": 1.5, "meta_label": "-50% vs base", "fuente": "Jira / Gestión Defectos", "responsable": "Ger. QA", "invertido": True},
                    {"id": "KPI-SW-07", "nombre": "Cobertura de Testing Automatizado", "um": "%", "meta": 80, "meta_label": "≥ 80%", "fuente": "SonarQube / JaCoCo", "responsable": "Ger. QA"},
                ],
            },
            {
                "id": "OTI04",
                "nombre": "Arquitectura Escalable y Modular",
                "kpis": [
                    {"id": "KPI-SW-08", "nombre": "Grado de Desacoplamiento del Core", "um": "%", "meta": 60, "meta_label": "≥ 60% al 2028", "fuente": "Architecture Review Board", "responsable": "Ger. Arquitectura SW"},
                    {"id": "KPI-SW-09", "nombre": "Funcionalidades Expuestas vía APIs", "um": "%", "meta": 70, "meta_label": "≥ 70% al 2028", "fuente": "API Management Platform", "responsable": "Ger. Arquitectura SW"},
                ],
            },
        ],
    },
    {
        "id": "infraestructura",
        "nombre": "Infraestructura",
        "subtitulo": "Escalabilidad, Rendimiento y Resiliencia",
        "color": "#174e79",
        "color_bg": "#e8f3fb",
        "otis": [
            {
                "id": "OTI05",
                "nombre": "Modelo Híbrido de Nube",
                "kpis": [
                    {"id": "KPI-INF-01", "nombre": "Reducción de Costos de Infraestructura", "um": "%", "meta": 30, "meta_label": "-30% a -50%", "fuente": "FinOps / Gestión Financiera", "responsable": "Ger. Infraestructura"},
                    {"id": "KPI-INF-02", "nombre": "Sucursales Migradas a AVD/DaaS", "um": "%", "meta": 80, "meta_label": "≥ 80% al 2028", "fuente": "Azure Portal / TDS", "responsable": "Ger. Infraestructura"},
                    {"id": "KPI-INF-03", "nombre": "Tiempo de Provisión de Entornos", "um": "Horas", "meta": None, "meta_label": "-60% vs base", "fuente": "ITSM / Azure DevOps", "responsable": "Ger. Infraestructura Cloud", "invertido": True},
                ],
            },
            {
                "id": "OTI06",
                "nombre": "FinOps",
                "kpis": [
                    {"id": "KPI-INF-04", "nombre": "Reducción del Gasto Cloud", "um": "%", "meta": 20, "meta_label": "-20% a -30% año 1", "fuente": "Azure Cost Management", "responsable": "CCoE / FinOps"},
                    {"id": "KPI-INF-05", "nombre": "Precisión del Forecast Cloud", "um": "%", "meta": 90, "meta_label": "≥ 90% precisión", "fuente": "Azure Cost Management", "responsable": "CCoE / Finanzas TI"},
                ],
            },
            {
                "id": "OTI07",
                "nombre": "Resiliencia Operacional",
                "kpis": [
                    {"id": "KPI-INF-06", "nombre": "Disponibilidad Canales Críticos", "um": "%", "meta": 99.95, "meta_label": "≥ 99.95%", "fuente": "Grafana Cloud", "responsable": "Ger. Operaciones TI"},
                    {"id": "KPI-INF-07", "nombre": "Tiempo Medio de Recuperación (MTTR)", "um": "minutos", "meta": 30, "meta_label": "-50% vs base", "fuente": "ITSM / Grafana Cloud", "responsable": "Ger. Operaciones TI", "invertido": True},
                ],
            },
            {
                "id": "OTI08",
                "nombre": "Plan de Obsolescencia Tecnológica",
                "kpis": [
                    {"id": "KPI-INF-08", "nombre": "Cobertura del Inventario Tecnológico", "um": "%", "meta": 100, "meta_label": "100% año 1", "fuente": "CMDB", "responsable": "Ger. Arquitectura"},
                    {"id": "KPI-INF-09", "nombre": "Reducción de Sistemas en Alta Obsolescencia", "um": "%", "meta": 50, "meta_label": "-50% al 2028", "fuente": "CMDB", "responsable": "Ger. Arquitectura"},
                ],
            },
        ],
    },
    {
        "id": "modelo-operativo",
        "nombre": "Modelo Operativo",
        "subtitulo": "Gestión End-to-End del Ciclo de Vida TI",
        "color": "#1a5e6b",
        "color_bg": "#e8f5f7",
        "otis": [
            {
                "id": "OTI09",
                "nombre": "Strategy to Portfolio",
                "kpis": [
                    {"id": "KPI-MO-01", "nombre": "Alineación del Portafolio con OTIs", "um": "%", "meta": 100, "meta_label": "100%", "fuente": "Jira / Portfolio", "responsable": "PMO/SPO"},
                    {"id": "KPI-MO-02", "nombre": "Inversión en Iniciativas de Alto Valor", "um": "%", "meta": 80, "meta_label": "≥ 80%", "fuente": "Sistema Portafolio", "responsable": "PMO/SPO"},
                ],
            },
            {
                "id": "OTI10",
                "nombre": "Requirement to Deploy",
                "kpis": [
                    {"id": "KPI-MO-03", "nombre": "Despliegues Automatizados CI/CD", "um": "%", "meta": 80, "meta_label": "≥ 80% año 1", "fuente": "Azure DevOps", "responsable": "Ger. DevOps"},
                    {"id": "KPI-MO-04", "nombre": "Tasa de Fallas en Despliegues", "um": "%", "meta": 5, "meta_label": "< 5% en régimen", "fuente": "Azure DevOps / ITSM", "responsable": "Ger. DevOps", "invertido": True},
                ],
            },
            {
                "id": "OTI11",
                "nombre": "Request to Fulfill",
                "kpis": [
                    {"id": "KPI-MO-05", "nombre": "Resolución Automática de Solicitudes", "um": "%", "meta": 60, "meta_label": "≥ 60% año 2", "fuente": "BMC Helix ITSM", "responsable": "Ger. Servicios TI"},
                    {"id": "KPI-MO-06", "nombre": "Satisfacción Usuario TI", "um": "%", "meta": 85, "meta_label": "≥ 85%", "fuente": "BMC Helix / Encuestas", "responsable": "Ger. Servicios TI"},
                ],
            },
            {
                "id": "OTI12",
                "nombre": "Detect to Correct",
                "kpis": [
                    {"id": "KPI-MO-07", "nombre": "Tiempo Medio de Detección (MTTD)", "um": "minutos", "meta": 15, "meta_label": "-50% vs base", "fuente": "Grafana / AIOps", "responsable": "Ger. Operaciones TI", "invertido": True},
                ],
            },
        ],
    },
    {
        "id": "observabilidad",
        "nombre": "Observabilidad",
        "subtitulo": "Visibilidad End-to-End y Métricas de Gestión TI",
        "color": "#2e5f2b",
        "color_bg": "#eaf5e9",
        "otis": [
            {
                "id": "OTI13",
                "nombre": "Monitoreo Proactivo",
                "kpis": [
                    {"id": "KPI-OBS-01", "nombre": "Cobertura Monitoreo Sistemas Críticos", "um": "%", "meta": 100, "meta_label": "100% año 1", "fuente": "Grafana Cloud", "responsable": "Ger. Observabilidad"},
                    {"id": "KPI-OBS-02", "nombre": "Incidentes Detectados Proactivamente", "um": "%", "meta": 70, "meta_label": "≥ 70% año 1", "fuente": "Grafana Cloud / ITSM", "responsable": "Ger. Observabilidad"},
                ],
            },
            {
                "id": "OTI14",
                "nombre": "Métricas de Gestión",
                "kpis": [
                    {"id": "KPI-OBS-03", "nombre": "Cobertura de Procesos TI con KPIs", "um": "%", "meta": 100, "meta_label": "100% año 1", "fuente": "Dashboard Ejecutivo TI", "responsable": "Oficina Gestión TI"},
                    {"id": "KPI-OBS-04", "nombre": "Cumplimiento SLAs Críticos", "um": "%", "meta": 95, "meta_label": "≥ 95%", "fuente": "BMC Helix / Dashboard SLAs", "responsable": "Ger. Servicios TI"},
                ],
            },
            {
                "id": "OTI15",
                "nombre": "Gobierno de Datos y Analítica",
                "kpis": [
                    {"id": "KPI-OBS-05", "nombre": "Calidad de Datos en Datasets Críticos", "um": "%", "meta": 90, "meta_label": "≥ 90% datasets c/ cal ≥85%", "fuente": "Data Quality Tool", "responsable": "CDO / Gobierno Datos"},
                    {"id": "KPI-OBS-06", "nombre": "Trazabilidad End-to-End de Datos", "um": "%", "meta": 100, "meta_label": "100% al 2028", "fuente": "Data Lineage / Catálogo", "responsable": "CDO / Gobierno Datos"},
                ],
            },
        ],
    },
    {
        "id": "sustentabilidad",
        "nombre": "Sustentabilidad",
        "subtitulo": "Marco ESG y Gobernanza de TI",
        "color": "#7f4e1c",
        "color_bg": "#fdf0e6",
        "otis": [
            {
                "id": "OTI16",
                "nombre": "Despapelización y Digitalización",
                "kpis": [
                    {"id": "KPI-SUS-01", "nombre": "Reducción del Consumo de Papel", "um": "%", "meta": 80, "meta_label": "-80% al 2028", "fuente": "Registros de Compras", "responsable": "Ger. Sustentabilidad"},
                    {"id": "KPI-SUS-02", "nombre": "Trámites Digitalizados", "um": "%", "meta": 70, "meta_label": "≥ 70% al 2028", "fuente": "Gestión Documental / ITSM", "responsable": "Ger. Procesos"},
                ],
            },
            {
                "id": "OTI17",
                "nombre": "Eficiencia Energética",
                "kpis": [
                    {"id": "KPI-SUS-03", "nombre": "PUE Data Centers", "um": "ratio", "meta": 1.35, "meta_label": "≥ 20% mejora vs base", "fuente": "DCIM / Medición energética", "responsable": "Ger. Infraestructura", "invertido": True},
                    {"id": "KPI-SUS-04", "nombre": "Reducción Consumo Energético Total", "um": "%", "meta": 20, "meta_label": "-20% a -30% al 2028", "fuente": "DCIM / Servicios eléctricos", "responsable": "Ger. Infraestructura"},
                ],
            },
            {
                "id": "OTI19",
                "nombre": "Marcos Normativos BCRA / IA / Seguridad",
                "kpis": [
                    {"id": "KPI-SUS-05", "nombre": "Nivel de Cumplimiento Normativo BCRA", "um": "%", "meta": 100, "meta_label": "100%; 0 obs. críticas", "fuente": "Auditoría / BCRA", "responsable": "Ger. Seguridad y Cumplimiento"},
                    {"id": "KPI-SUS-06", "nombre": "Incidentes Críticos de Seguridad (P1)", "um": "cantidad", "meta": 0, "meta_label": "0 incidentes P1", "fuente": "SOC / SIEM", "responsable": "CISO", "invertido": True},
                ],
            },
        ],
    },
    {
        "id": "ia",
        "nombre": "Inteligencia Artificial",
        "subtitulo": "Copilot · Agentes · AIOps · Datos Gobernados",
        "color": "#5b2e91",
        "color_bg": "#f0eaf8",
        "otis": [
            {
                "id": "OTI20",
                "nombre": "IA en Experiencia de Cliente",
                "kpis": [
                    {"id": "KPI-IA-01", "nombre": "NPS/CSAT Canales con IA", "um": "puntos NPS", "meta": 15, "meta_label": "+15% a +25%", "fuente": "Encuestas / CRM / Analytics", "responsable": "Ger. IA / Canales Digitales"},
                    {"id": "KPI-IA-02", "nombre": "Interacciones Automatizadas con IA", "um": "%", "meta": 60, "meta_label": "≥ 60% año 2", "fuente": "Plataforma Chatbots / CRM", "responsable": "Ger. IA / Atención Digital"},
                ],
            },
            {
                "id": "OTI21",
                "nombre": "IA para Productividad Operativa",
                "kpis": [
                    {"id": "KPI-IA-03", "nombre": "Ganancia de Productividad con IA", "um": "%", "meta": 30, "meta_label": "+30% a +50%", "fuente": "Viva Insights / GitHub Copilot", "responsable": "Ger. IA / RRHH"},
                    {"id": "KPI-IA-04", "nombre": "Automatización Tareas Repetitivas", "um": "%", "meta": 60, "meta_label": "≥ 60% año 2", "fuente": "Power Platform / RPA", "responsable": "Ger. IA / Procesos"},
                ],
            },
            {
                "id": "OTI22",
                "nombre": "IA en el Modelo Operativo TI",
                "kpis": [
                    {"id": "KPI-IA-05", "nombre": "Automatización Tareas Operativas TI", "um": "%", "meta": 60, "meta_label": "≥ 60% año 2", "fuente": "AIOps / ITSM / Grafana", "responsable": "Ger. Operaciones TI / IA"},
                    {"id": "KPI-IA-06", "nombre": "Decisiones Operativas Asistidas por IA", "um": "%", "meta": 70, "meta_label": "≥ 70% año 2", "fuente": "Dashboard AIOps", "responsable": "Ger. Operaciones TI / IA"},
                ],
            },
        ],
    },
]

# ── Datos históricos seed ────────────────────────────────
KPI_HISTORICO = {
    "KPI-SW-01":  [8,    14,   21,   29,   35],
    "KPI-SW-02":  [22,   24,   27,   30,   33],
    "KPI-SW-03":  [0,    12,   28,   45,   62],
    "KPI-SW-04":  [None, None, None, None, None],
    "KPI-SW-05":  [None, None, None, None, None],
    "KPI-SW-06":  [5.2,  4.6,  3.8,  3.0,  2.4],
    "KPI-SW-07":  [18,   28,   42,   58,   68],
    "KPI-SW-08":  [None, None, None, None, None],
    "KPI-SW-09":  [None, None, None, None, None],
    "KPI-INF-01": [3,    7,    12,   18,   23],
    "KPI-INF-02": [0,    5,    14,   28,   41],
    "KPI-INF-03": [None, None, None, None, None],
    "KPI-INF-04": [None, None, None, None, None],
    "KPI-INF-05": [None, None, None, None, None],
    "KPI-INF-06": [98.8, 99.1, 99.42, 99.68, 99.82],
    "KPI-INF-07": [142,  118,  95,   72,   55],
    "KPI-INF-08": [None, None, None, None, None],
    "KPI-INF-09": [None, None, None, None, None],
    "KPI-MO-01":  [None, None, None, None, None],
    "KPI-MO-02":  [None, None, None, None, None],
    "KPI-MO-03":  [12,   24,   38,   55,   68],
    "KPI-MO-04":  [None, None, None, None, None],
    "KPI-MO-05":  [8,    15,   24,   36,   48],
    "KPI-MO-06":  [62,   67,   72,   77,   81],
    "KPI-MO-07":  [88,   72,   55,   38,   28],
    "KPI-OBS-01": [35,   50,   65,   80,   90],
    "KPI-OBS-02": [18,   28,   38,   52,   61],
    "KPI-OBS-03": [None, None, None, None, None],
    "KPI-OBS-04": [72,   78,   83,   88,   91],
    "KPI-OBS-05": [None, None, None, None, None],
    "KPI-OBS-06": [None, None, None, None, None],
    "KPI-SUS-01": [5,    14,   28,   42,   55],
    "KPI-SUS-02": [None, None, None, None, None],
    "KPI-SUS-03": [1.82, 1.74, 1.65, 1.56, 1.47],
    "KPI-SUS-04": [None, None, None, None, None],
    "KPI-SUS-05": [68,   74,   81,   88,   93],
    "KPI-SUS-06": [None, None, None, None, None],
    "KPI-IA-01":  [0,    2,    5,    9,    12],
    "KPI-IA-02":  [4,    10,   19,   31,   44],
    "KPI-IA-03":  [0,    5,    11,   18,   24],
    "KPI-IA-04":  [None, None, None, None, None],
    "KPI-IA-05":  [6,    14,   24,   36,   48],
    "KPI-IA-06":  [None, None, None, None, None],
}

def get_kpi_data(kpi_id):
    valores = KPI_HISTORICO.get(kpi_id, [None]*5)
    return [{"periodo": p, "valor": v} for p, v in zip(PERIODOS, valores)]

def get_all_kpis():
    result = []
    for pilar in PILARES:
        for oti in pilar["otis"]:
            for kpi in oti["kpis"]:
                result.append({**kpi, "pilar_id": pilar["id"], "pilar_nombre": pilar["nombre"], "oti_nombre": oti["nombre"]})
    return result

def get_pilar_by_id(pilar_id):
    return next((p for p in PILARES if p["id"] == pilar_id), None)
