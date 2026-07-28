# Arquitectura Multiagente para el Análisis Económico

Este documento describe la arquitectura del sistema multiagente diseñado para analizar las relaciones económicas entre Ecuador y el contexto macroeconómico global. El sistema está estructurado mediante un flujo de trabajo dirigido (DAG), coordinado centralmente y compuesto por un **Agente Coordinador**, **ocho Agentes Especializados** y **seis Subagentes operacionales**.

---

## 📐 1. Diagrama de Flujo Multiagente (Mermaid)

El siguiente diagrama detalla las interacciones, dependencias y la secuencia de transmisión de información entre el Agente Coordinador, los Agentes Especializados, los Subagentes y el punto de **Validación Humana**.

```mermaid
graph TD
    %% Nodos Principales
    COORD["Agente Coordinador<br/>(coordinator)"]
    HUMAN["Validación Humana<br/>(Human-in-the-Loop)"]

    %% Agentes Especializados
    SRC_AGT["Agente de Fuentes<br/>(source_agent)"]
    DATA_AGT["Agente de Datos<br/>(data_agent)"]
    VAL_AGT["Agente de Validación<br/>(validation_agent)"]
    ECON_ANALYSIS["Agente de Análisis Económico<br/>(economic_analysis_agent)"]
    ECONOMETRIC["Agente Econométrico<br/>(econometric_agent)"]
    VIS_AGT["Agente de Visualización<br/>(visualization_agent)"]
    REPORT_AGT["Agente de Reportes<br/>(report_agent)"]
    AUDIT_AGT["Agente de Auditoría<br/>(audit_agent)"]

    %% Subagentes
    SUB_NAT["Subagente Datos Nacionales<br/>(national_data_subagent)"]
    SUB_INT["Subagente Datos Int.<br/>(international_data_subagent)"]
    SUB_LIT["Subagente Literatura<br/>(literature_subagent)"]
    SUB_CLEAN["Subagente Limpieza<br/>(cleaning_subagent)"]
    SUB_CHARTS["Subagente Gráficos<br/>(charts_subagent)"]
    SUB_REF["Subagente Citas APA<br/>(references_subagent)"]

    %% Conexiones de Control
    COORD -->|Inicializa & Asigna| SRC_AGT
    COORD -->|Orquesta DAG| DATA_AGT
    COORD -->|Supervisa Calidad| VAL_AGT
    COORD -->|Solicita Revisión| HUMAN

    %% Flujo de Ingesta y Datos
    SRC_AGT -->|Invoca| SUB_NAT
    SRC_AGT -->|Invoca| SUB_INT
    SRC_AGT -->|Invoca| SUB_LIT
    SRC_AGT -->|Manifest de Fuentes| DATA_AGT

    SUB_NAT -->|Series Raw BCE/INEC| DATA_AGT
    SUB_INT -->|Series Raw FRED/WB/Yahoo| DATA_AGT

    DATA_AGT -->|Dataset Crudo Consolidado| VAL_AGT
    VAL_AGT -->|Invoca| SUB_CLEAN
    SUB_CLEAN -->|Series Ajustadas| VAL_AGT
    VAL_AGT -->|Dataset Validad Master| ECON_ANALYSIS
    VAL_AGT -->|Dataset Validad Master| ECONOMETRIC

    %% Flujo de Análisis y Econometría
    ECON_ANALYSIS -->|Indicadores & Coyuntura| VIS_AGT
    ECONOMETRIC -->|Resultados VAR/VEC & IRF| VIS_AGT

    VIS_AGT -->|Invoca| SUB_CHARTS
    SUB_CHARTS -->|Renders 300 DPI| VIS_AGT

    ECON_ANALYSIS -->|Evidencia Cuantitativa| HUMAN
    ECONOMETRIC -->|Modelos & Pruebas| HUMAN
    VIS_AGT -->|Dashboard Interactivo| HUMAN

    %% Flujo Post Aprobación Humana
    HUMAN -->|Aprobación Registrada| REPORT_AGT
    REPORT_AGT -->|Invoca| SUB_REF
    SUB_REF -->|Bibliografía Auditada| REPORT_AGT

    REPORT_AGT -->|Borrador Informe MD/PDF| AUDIT_AGT
    AUDIT_AGT -->|Certificado de Trazabilidad| COORD
    AUDIT_AGT -->|Bitacora Final| COORD
```

---

## 🤖 2. Roles de Agentes Especializados

1. **`coordinator` (Agente Coordinador):**
   - Administra el estado global del proyecto, gestiona el cronograma de tareas (`config/tasks.yaml`) e impone el control de calidad.
   - Es el responsable de solicitar y verificar la firma de **Validación Humana** antes del paso a producción.

2. **`source_agent` (Agente de Prospección de Fuentes):**
   - Investiga y valida la autenticidad de endpoints de datos oficiales (BCE, INEC, FRED, Banco Mundial, CEPAL, Yahoo Finance).
   - Produce el manifiesto de fuentes oficiales (`outputs/sources_manifest.json`).

3. **`data_agent` (Agente de Ingesta de Datos):**
   - Ejecuta los pipelines de extracción automatizada y guarda la evidencia original e inalterada en `data/raw/`.

4. **`validation_agent` (Agente de Control de Calidad):**
   - Aplica pruebas de consistencia matemática, detección de outliers e imputación transparente. Garantiza cero nulos no declarados en `data/processed/macro_dataset_master.parquet`.

5. **`economic_analysis_agent` (Agente de Análisis Económico):**
   - Interpreta los agregados macroeconómicos bajo la teoría de una economía dolarizada, abierta y pequeña. Calcula indicadores de vulnerabilidad externa y términos de intercambio.

6. **`econometric_agent` (Agente Econométrico):**
   - Estima modelos de series de tiempo (VAR/VEC), realiza pruebas de cointegración de Johansen, pruebas de causalidad de Granger y simula Funciones de Respuesta a Impulso (IRF).

7. **`visualization_agent` (Agente de Visualización):**
   - Genera representaciones gráficas estáticas en alta resolución (300 DPI) y dashboards interactivos HTML con anotaciones técnicas explícitas.

8. **`report_agent` (Agente de Redacción):**
   - Redacta el informe final ejecutivo y académico en Markdown y PDF, asegurando la inclusión del visto bueno humano y citas cruzadas exactas.

9. **`audit_agent` (Agente de Auditoría y Trazabilidad):**
   - Revisa de forma autónoma el 100% del informe final frente al dataset validado para garantizar cero alucinaciones y reproducibilidad exacta de los resultados.

---

## 🛠️ 3. Interacción con Subagentes Operacionales

Los Subagentes son unidades ejecutoras especializadas en micro-tareas específicas invocadas por los Agentes Principales:

- **`national_data_subagent`:** Parseo y extracción directa de series del BCE e INEC.
- **`international_data_subagent`:** Conexión con conectores API de FRED, World Bank y Yahoo Finance.
- **`literature_subagent`:** Recopilación de marcos teóricos sobre dolarización y choques externos.
- **`cleaning_subagent`:** Aplicación de filtros de suavizado, desestacionalización y tratamiento de frecuencias.
- **`charts_subagent`:** Renderizado técnico modular con `matplotlib`, `seaborn` y `plotly`.
- **`references_subagent`:** Formateo y validación de referencias bibliográficas en formato APA 7ma edición.

---

## 🛡️ 4. Protocolo de Gobernanza y Validación Humana

1. **Prohibición Estricta de Alucinaciones:** Ningún agente tiene permitido generar o estimar datos de fuentes no verificadas en `config/sources.yaml`.
2. **Punto de Control Obligatorio (`task_07_aprobacion_humana`):** El flujo se detiene automáticamente tras la fase econométrica y visual. Se genera un archivo de síntesis ([solicitud_aprobacion_humana.md](file:///C:/Users/MY%20DELL/Documents/analisis-contexto-nacional-global/solicitud_aprobacion_humana.md)) y el sistema espera la confirmación explícita del docente/investigador humano.
3. **Registro en Bitácora (`docs/bitacora_agentes.md`):** Cada acción, parámetro de modelo y resultado queda registrado con marca temporal ISO 8601 y firma digital del agente interviniente.
