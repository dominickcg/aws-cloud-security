# Matriz de Nivel de Impacto

Material de referencia para la **Etapa 2.2 — Análisis de Riesgos** del proceso de gestión de riesgos según ISO/IEC 27005:2022.

Utilice esta matriz para asignar el nivel de impacto a cada escenario de riesgo identificado en la Etapa 2.1.

---

## Niveles de Impacto

| Nivel | Valor | Descripción | Ejemplos en el contexto del Tribunal |
|---|:---:|---|---|
| **Crítico** | 4 | Compromiso de datos con validez jurídica, exposición masiva de datos sensibles de recurrentes, invalidación de resoluciones firmadas, sanciones legales graves, daño irreparable a la credibilidad institucional | Compromiso de claves KMS que invalida la firma digital de resoluciones; alteración de sentencias firmadas con fuerza vinculante; exfiltración masiva de PII de recurrentes en casos de hábeas corpus o amparo por salud; violación de la Ley 29733 con sanciones de la Autoridad Nacional de Protección de Datos Personales |
| **Alto** | 3 | Interrupción prolongada del servicio público (>4 horas), exposición parcial de datos personales, pérdida de datos no recuperable inmediatamente, daño reputacional significativo | Caída del portal ciudadano por fallo de una AZ sin recuperación automática; pérdida de la base de datos RDS sin backup reciente; acceso no autorizado a un bucket S3 con resoluciones; exposición de credenciales de base de datos que permite acceso a datos de recurrentes |
| **Medio** | 2 | Degradación del servicio, pérdida parcial de funcionalidad, impacto operativo interno, incidente contenido sin exposición de datos | Fallo de la función Lambda que impide firmar nuevas resoluciones temporalmente; saturación de RDS que ralentiza las consultas del portal; pérdida de métricas de CloudWatch que reduce la visibilidad operativa; degradación del rendimiento del ALB |
| **Bajo** | 1 | Impacto menor, recuperación rápida (<1 hora), sin exposición de datos, sin afectación al servicio público | Error en una consulta específica del portal con reintento exitoso; fallo transitorio de una función Lambda con recuperación automática; alerta falsa en CloudWatch; interrupción breve de un servicio interno sin impacto en usuarios |

---

## Guía de Uso

1. Para cada escenario de riesgo identificado, evalúe el impacto potencial sobre las dimensiones de seguridad afectadas (confidencialidad, integridad, disponibilidad, trazabilidad).
2. Seleccione el nivel cuya descripción mejor refleje las consecuencias del escenario en el contexto del tribunal.
3. Registre el **valor numérico** correspondiente para utilizarlo en la Matriz de Evaluación de Riesgos.

> **Nota**: Los ejemplos están contextualizados a la arquitectura del Portal de Gestión Documental y Jurisdiccional del Tribunal de Control Constitucional. Considere el apetito de riesgo institucional: tolerancia nula para integridad de resoluciones y confidencialidad de datos sensibles de recurrentes.

---

*Fuente: Etapa 1 — Establecimiento del Contexto, sección 1.3 (Criterios de Riesgo)*
