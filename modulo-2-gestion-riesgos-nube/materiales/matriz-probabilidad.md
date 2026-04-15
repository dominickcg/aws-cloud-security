# Matriz de Nivel de Probabilidad

Material de referencia para la **Etapa 2.2 — Análisis de Riesgos** del proceso de gestión de riesgos según ISO/IEC 27005:2022.

Utilice esta matriz para asignar el nivel de probabilidad a cada escenario de riesgo identificado en la Etapa 2.1.

---

## Niveles de Probabilidad

| Nivel | Valor | Descripción | Consideraciones |
|---|:---:|---|---|
| **Muy probable** | 4 | Es esperable que ocurra en el corto plazo (dentro de los próximos 12 meses) dadas las condiciones actuales de la arquitectura | Aplica a riesgos donde no hay controles implementados o los controles existentes son claramente insuficientes. Ejemplos: fallo de RDS sin Multi-AZ como punto único de fallo, incidentes no detectados por falta de alarmas, exposición de credenciales en texto plano en EC2, Security Groups con puertos 22/3389 abiertos a 0.0.0.0/0 |
| **Probable** | 3 | Podría ocurrir en el mediano plazo (1-3 años); existen condiciones que lo facilitan pero hay controles parciales | Aplica a riesgos donde hay algún control pero insuficiente. Ejemplos: inyección SQL con RDS en subred privada pero sin WAF, acceso no autorizado a S3 con políticas básicas pero sin cifrado del lado del servidor |
| **Posible** | 2 | Poco probable en condiciones normales; existen controles efectivos o la amenaza requiere capacidades avanzadas | Aplica a riesgos mitigados por servicios gestionados de AWS o por controles robustos. Ejemplos: compromiso de claves KMS gestionadas por AWS, explotación de vulnerabilidades en servicios serverless gestionados |
| **Poco probable** | 1 | Excepcional; requiere la convergencia de múltiples factores improbables o capacidades de actor estatal avanzado | Aplica a escenarios extremos como compromiso simultáneo de múltiples capas de seguridad de AWS, fallo catastrófico de la infraestructura global de AWS, o ataque coordinado de un actor estatal con recursos ilimitados contra servicios gestionados |

---

## Guía de Uso

1. Para cada escenario de riesgo identificado, revise las **consideraciones** de cada nivel.
2. Seleccione el nivel cuya descripción mejor refleje las condiciones actuales de la arquitectura del tribunal.
3. Registre el **valor numérico** correspondiente para utilizarlo en la Matriz de Evaluación de Riesgos.

> **Nota**: Los niveles de probabilidad están calibrados para la arquitectura específica del Portal de Gestión Documental y Jurisdiccional del Tribunal de Control Constitucional. Las consideraciones reflejan las vulnerabilidades intencionales y los controles existentes de la solución.

---

*Fuente: Etapa 1 — Establecimiento del Contexto, sección 1.3 (Criterios de Riesgo)*
