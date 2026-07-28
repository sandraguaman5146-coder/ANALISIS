# Fuentes de Datos Económicos

Este documento detalla las fuentes primarias y secundarias de información utilizadas para analizar las relaciones económicas entre Ecuador y el contexto macroeconómico global.

---

## 🏛️ 1. Fuentes Nacionales (Ecuador)

| Institución | Nombre de la Serie / Reporte | Frecuencia | Tipo de Información | Sitio / API |
| :--- | :--- | :--- | :--- | :--- |
| **Banco Central del Ecuador (BCE)** | Cuentas Nacionales Trimestrales | Trimestral | PIB real, consumo, inversión, exportaciones, importaciones. | [bce.fin.ec](https://contenido.bce.fin.ec) |
| **Banco Central del Ecuador (BCE)** | Balanza de Pagos y Balanza Comercial | Mensual / Trimestral | Exportaciones petroleras/no petroleras, remesas familiares, IED. | [bce.fin.ec](https://contenido.bce.fin.ec) |
| **Banco Central del Ecuador (BCE)** | Información Estadística Mensual (IEM) | Mensual | Reservas Internacionales, crédito, tasas de interés domésticas. | [bce.fin.ec](https://contenido.bce.fin.ec) |
| **INEC** | IPC e Indicadores Laborales (ENEMDU) | Mensual / Trimestral | Inflación nacional, tasa de desempleo y empleo adecuado. | [ecuadorencifras.gob.ec](https://www.ecuadorencifras.gob.ec) |
| **Ministerio de Finanzas (MEF)** | Ejecución Presupuestaria SPNF | Mensual / Anual | Ingresos petroleros/tributarios, déficit fiscal, deuda pública. | [finanzas.gob.ec](https://www.finanzas.gob.ec) |

---

## 🌐 2. Fuentes Internacionales y Globales

| Institución / Plataforma | Nombre de la Serie | Frecuencia | Cobertura | Método de Acceso |
| :--- | :--- | :--- | :--- | :--- |
| **FRED (St. Louis Fed)** | Precio Petróleo WTI (`DCOILWTICO`) | Diario / Mensual | Cotización internacional del crudo West Texas. | API de FRED (`fredapi`) |
| **FRED (St. Louis Fed)** | Tasa de Interés Fed (`FEDFUNDS`) | Mensual | Tasa de política monetaria de la Reserva Federal. | API de FRED (`fredapi`) |
| **FRED (St. Louis Fed)** | Índice del Dólar US (`DTWEXBGS`) | Diario / Mensual | Apreciación / Depreciación del USD en mercados globales. | API de FRED (`fredapi`) |
| **Banco Mundial (World Bank)** | Indicadores WDI (GDP, IED, Trade) | Anual | Comparativas de Ecuador y socios (EEUU, China, UE, LatAm). | World Bank Open API |
| **Yahoo Finance** | Futuros WTI (`CL=F`) y Mercado | Diario | Precios spot y futuros de commodities de exportación. | `yfinance` Python |
| **JP Morgan / Ámbito** | Riesgo País Ecuador (EMBI+) | Diario | Spread de bonos soberanos sobre el tesoro estadounidense. | Scraping / Financial Feed |

---

## 🛠️ 3. Estrategia de Descarga e Integración

1. **Automatización:** Ejecución de `scripts/download_data.py` mediante conectores REST API.
2. **Filtros de Calidad:** Verificación de tipos de datos, imputación razonada de valores faltantes y homologación de fechas.
3. **Resguardo de Datos Raw:** Almacenamiento en `data/raw/` en formato CSV/Parquet para trazabilidad auditada.
