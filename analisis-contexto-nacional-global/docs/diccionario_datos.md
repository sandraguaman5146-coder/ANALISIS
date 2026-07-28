# Diccionario de Datos Económicos

Este documento define la estructura, codificación, frecuencia y unidades de medida de las variables macroeconómicas y financieras almacenadas en el sistema.

---

## 📌 Variables Nacionales (Ecuador)

| Variable | Código | Frecuencia | Unidad de Medida | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| **PIB Real Trimestral** | `PIB_REAL` | Trimestral | Miles de USD (base 2007) | Producto Interno Bruto desestacionalizado y real de Ecuador. |
| **Balanza Comercial Petrolera** | `BC_PET` | Mensual | Miles de USD FOB | Saldo entre exportaciones de crudo/derivados e importaciones de combustibles. |
| **Balanza Comercial No Petrolera**| `BC_NO_PET` | Mensual | Miles de USD FOB | Saldo comercial de bienes no petroleros (banano, camarón, cacao, manufacturas). |
| **Flujo de Remesas** | `REMESAS` | Trimestral | Millones de USD | Ingreso de giros familiares desde el exterior (EEUU, España, Italia, etc.). |
| **Inversión Extranjera Directa** | `IED` | Trimestral | Millones de USD | Flujos netos de IED recibidos por sector económico. |
| **Reserva Internacional** | `RIR` | Mensual | Millones de USD | Saldo de la Reserva Internacional administrada por el BCE. |
| **Riesgo País EMBI** | `EMBI_ECU` | Diario/Mensual | Puntos Básicos (pb) | Indicador EMBI Ecuador de JP Morgan sobre bonos soberanos. |
| **Inflación IPC** | `IPC_EC` | Mensual | Variación % Anual | Variación del Índice de Precios al Consumidor urbano. |

---

## 🌎 Variables Internacionales / Globales

| Variable | Código | Frecuencia | Unidad de Medida | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| **Precio Petróleo WTI** | `WTI` | Diario/Mensual | USD / Barril | Cotización de referencia del crudo West Texas Intermediate. |
| **Tasa de Interés Fed** | `FEDFUNDS` | Mensual | Porcentaje (%) | Tasa efectiva de fondos federales de Estados Unidos. |
| **Índice del Dólar** | `DXY` | Diario/Mensual | Índice (base 100) | Fuerza del Dólar estadounidense frente a una canasta de divisas globales. |
| **IPC Estados Unidos** | `US_CPI` | Mensual | Variación % Anual | Inflación en Estados Unidos (afecta tasa de interés real y remesas). |
| **Crecimiento PIB EEUU** | `US_GDP_GROWTH`| Trimestral | Variación % Anual | Ritmo de crecimiento de la economía de Estados Unidos. |
| **Crecimiento PIB China** | `CN_GDP_GROWTH`| Trimestral | Variación % Anual | Ritmo de crecimiento de la economía de China (principal comprador no petrolero). |

---

## 🧮 Indicadores Derivados / Calculados

| Indicador | Código | Fórmula / Definición | Objetivo |
| :--- | :--- | :--- | :--- |
| **Términos de Intercambio** | `TOT` | $(P_{exportaciones} / P_{importaciones}) \times 100$ | Capacidad adquisitiva de las exportaciones. |
| **Apertura Comercial** | `TRADE_OPENNESS` | $(Exp + Imp) / PIB \times 100$ | Grado de integración de Ecuador en el comercio global. |
| **Dependencia Petrolera** | `OIL_DEP` | $Exp_{petroleras} / Exp_{totales} \times 100$ | Exposición de las exportaciones al ciclo del petróleo. |
| **Vulnerabilidad Externa** | `EXT_VULNERABILITY` | $(DeudaExt + Importaciones) / RIR$ | Cobertura de la Reserva Internacional ante compromisos externos. |
