# Etapa 2.3: Evaluación de Riesgos

## Proceso de Gestión de Riesgos según ISO/IEC 27005:2022

### Solución: Portal de Gestión Documental y Jurisdiccional — Tribunal de Control Constitucional

---

## Índice

- [Metodología de Evaluación](#metodología-de-evaluación)
- [Servicios de AWS como Herramientas de Evaluación](#servicios-de-aws-como-herramientas-de-evaluación)
- [Comparación contra Umbrales de Aceptación](#comparación-contra-umbrales-de-aceptación)
- [Priorización de Riesgos para Tratamiento](#priorización-de-riesgos-para-tratamiento)

---

## Metodología de Evaluación

La evaluación de riesgos toma como insumo los niveles de riesgo calculados en la Etapa 2.2 (Análisis) y los compara contra los **criterios de aceptación** definidos en la Etapa 1 (sección 1.3). El objetivo es clasificar cada riesgo según su aceptabilidad y priorizar aquellos que requieren tratamiento.

Los criterios de aceptación del tribunal son:

| Clasificación | Criterio |
|---|---|
| **Inaceptable** | Riesgos de nivel Crítico. Cualquier riesgo que comprometa la integridad de resoluciones firmadas o la confidencialidad de datos sensibles de recurrentes. |
| **Requiere tratamiento** | Riesgos de nivel Alto. Riesgos que afecten la disponibilidad del portal por más de 4 horas. Riesgos que expongan datos personales. |
| **Aceptable con monitoreo** | Riesgos de nivel Medio, siempre que existan controles de detección. |
| **Aceptable** | Riesgos de nivel Bajo con controles existentes efectivos. |

---

## Servicios de AWS como Herramientas de Evaluación

### AWS Security Hub (exposure findings)

Security Hub genera hallazgos de exposición que correlacionan señales de múltiples fuentes, evalúan configuraciones y accesibilidad de red, y priorizan hallazgos con clasificación de severidad. Permite comparar directamente los hallazgos contra los umbrales de aceptación definidos en la Etapa 1, facilitando la evaluación automatizada de riesgos.

El security score contra el estándar AWS Foundational Security Best Practices (FSBP) proporciona una métrica cuantitativa del estado general de seguridad de la cuenta, complementando la evaluación cualitativa por escenario.

---

## Comparación contra Umbrales de Aceptación

La siguiente tabla clasifica cada escenario de riesgo según los criterios de aceptación del tribunal:

| ID | Nivel de riesgo | Clasificación | Justificación |
|---|---|---|---|
| R-03 | Crítico | **Inaceptable** | Compromete la confidencialidad de la credencial que da acceso a datos sensibles |
| R-05 | Crítico | **Inaceptable** | Compromete la confidencialidad de datos personales sensibles de recurrentes |
| R-06 | Crítico | **Inaceptable** | Exfiltración masiva de PII de las categorías más protegidas por la Ley 29733 |
| R-08 | Crítico | **Inaceptable** | Compromete confidencialidad e integridad de datos jurisdiccionales y PII |
| R-21 | Crítico | **Inaceptable** | Permite que ataques en curso pasen desapercibidos, amplificando todos los demás riesgos |
| R-23 | Crítico | **Inaceptable** | Credencial en texto plano es la raíz de la cadena de riesgo más crítica |
| R-24 | Crítico | **Inaceptable** | Sin rotación, una credencial comprometida permanece válida indefinidamente |
| R-01 | Alto | **Requiere tratamiento** | Afecta disponibilidad del portal por más de 4 horas |
| R-02 | Alto | **Requiere tratamiento** | Afecta disponibilidad del servicio público |
| R-04 | Alto | **Requiere tratamiento** | Daño reputacional significativo a la institución |
| R-07 | Alto | **Requiere tratamiento** | Pérdida de datos jurisdiccionales y PII |
| R-09 | Alto | **Requiere tratamiento** | Exposición de datos personales |
| R-10 | Alto | **Requiere tratamiento** | Compromete confidencialidad de documentos antes de publicación |
| R-11 | Alto | **Requiere tratamiento** | Compromete integridad de resoluciones con valor jurídico |
| R-13 | Alto | **Requiere tratamiento** | Compromete integridad del sistema de firma digital |
| R-19 | Alto | **Requiere tratamiento** | Impide detección de tráfico malicioso y análisis forense |
| R-12 | Medio | **Aceptable con monitoreo** | Requiere controles de detección (versionado, replicación) |
| R-14 | Medio | **Aceptable con monitoreo** | Requiere monitoreo de uso de roles IAM |
| R-16 | Medio | **Aceptable con monitoreo** | KMS tiene protecciones robustas; monitorear uso de claves |
| R-17 | Medio | **Aceptable con monitoreo** | KMS tiene período de espera para eliminación; monitorear eventos |
| R-18 | Medio | **Aceptable con monitoreo** | Requiere monitoreo de cambios en Security Groups via Config |
| R-20 | Medio | **Aceptable con monitoreo** | Requiere monitoreo de tráfico VPN y actividad anómala |
| R-22 | Medio | **Aceptable con monitoreo** | Requiere protección de logs (Object Lock, validación de integridad) |
| R-15 | Bajo | **Aceptable** | Lambda es servicio gestionado con alta disponibilidad |

### Resumen de clasificación

| Clasificación | Cantidad | Porcentaje |
|---|---|---|
| Inaceptable | 7 | 29% |
| Requiere tratamiento | 9 | 38% |
| Aceptable con monitoreo | 7 | 29% |
| Aceptable | 1 | 4% |

---

## Priorización de Riesgos para Tratamiento

### Prioridad 1: Cadena de riesgo R-03 → R-23 → R-05 → R-06

Esta cadena representa el vector de ataque más crítico de la arquitectura. El compromiso de EC2 (R-03) expone la credencial en texto plano (R-23), que habilita el acceso a RDS (R-05), que permite la exfiltración masiva de PII (R-06).

**Tratamiento recomendado**: AWS Secrets Manager para reemplazar la credencial en texto plano por un secreto gestionado con rotación automática. Este único control rompe la cadena completa y trata simultáneamente R-03, R-05, R-23 y R-24.

### Prioridad 2: Inyección SQL y ataques web (R-02, R-04, R-08)

El portal web es el punto de entrada público y no cuenta con protección WAF. La inyección SQL (R-08) es un riesgo Crítico que compromete directamente los datos jurisdiccionales y la PII.

**Tratamiento recomendado**: AWS WAF con reglas administradas `AWSManagedRulesSQLiRuleSet` y `AWSManagedRulesCommonRuleSet` asociado al ALB.

### Prioridad 3: Integridad de resoluciones firmadas (R-11, R-12)

Las resoluciones firmadas digitalmente tienen valor jurídico vinculante. Su alteración o eliminación es inaceptable según el apetito de riesgo del tribunal (cero tolerancia en integridad).

**Tratamiento recomendado**: S3 Object Lock en modo Compliance para garantizar inmutabilidad absoluta de las resoluciones firmadas.

### Prioridad 4: Continuidad de datos (R-07, R-12)

RDS sin Multi-AZ y sin política de backups verificada representa un riesgo Alto de pérdida de datos jurisdiccionales.

**Tratamiento recomendado**: AWS Backup con plan automatizado para RDS, política de retención definida y verificación de puntos de recuperación.

### Prioridad 5: Detección y monitoreo (R-21, R-24)

La ausencia de alarmas en CloudWatch permite que incidentes pasen desapercibidos. La comunicación automática de hallazgos es esencial para cerrar el ciclo de gestión de riesgos.

**Tratamiento recomendado**: Amazon EventBridge + Amazon SNS para automatizar la notificación de hallazgos de seguridad de alta severidad.
