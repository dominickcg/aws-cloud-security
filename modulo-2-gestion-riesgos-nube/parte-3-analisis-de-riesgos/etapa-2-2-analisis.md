# Etapa 2.2: Análisis de Riesgos

## Proceso de Gestión de Riesgos según ISO/IEC 27005:2022

### Solución: Portal de Gestión Documental y Jurisdiccional — Tribunal de Control Constitucional

---

## Índice

- [Metodología de Análisis](#metodología-de-análisis)
- [Servicios de AWS como Herramientas de Análisis](#servicios-de-aws-como-herramientas-de-análisis)
- [Asignación de Probabilidad e Impacto](#asignación-de-probabilidad-e-impacto)
- [Cálculo del Nivel de Riesgo](#cálculo-del-nivel-de-riesgo)

---

## Metodología de Análisis

El análisis de riesgos toma como insumo los 24 escenarios identificados en la Etapa 2.1 y asigna a cada uno un nivel de **probabilidad** y un nivel de **impacto** utilizando los criterios definidos en la Etapa 1 (sección 1.3). La combinación de ambos niveles determina el **nivel de riesgo** resultante.

El análisis se realiza de forma cualitativa, utilizando las escalas de 4 niveles definidas en los criterios de riesgo:

- **Probabilidad**: Muy probable, Probable, Posible, Poco probable
- **Impacto**: Crítico, Alto, Medio, Bajo

Para cada escenario se consideran:
- Los controles existentes que reducen la probabilidad o el impacto.
- La evidencia proporcionada por los servicios de seguridad de AWS (Inspector, Config, Macie, Security Hub).
- El contexto específico de la arquitectura del tribunal documentado en la Etapa 1.

---

## Servicios de AWS como Herramientas de Análisis

Los siguientes servicios proporcionan insumos cuantitativos y cualitativos para el análisis de probabilidad e impacto:

### Amazon Inspector

Proporciona puntuación de severidad CVSS ajustada al entorno para vulnerabilidades en EC2 y Lambda. Examina las métricas de seguridad del NVD y las ajusta según el contexto de la infraestructura (por ejemplo, reduce la severidad si una instancia vulnerable no tiene ruta de red abierta a internet). Alimenta directamente el análisis de probabilidad e impacto de los escenarios R-03, R-04, R-13 y R-14.

### AWS Security Hub

Centraliza y correlaciona hallazgos de Inspector, GuardDuty, Macie, Config e IAM Access Analyzer en un solo panel. Ejecuta verificaciones automáticas de seguridad contra estándares como AWS Foundational Security Best Practices (FSBP). Calcula puntuaciones de seguridad por cuenta y por estándar, proporcionando una vista consolidada de todos los hallazgos con severidad asignada para analizar riesgos de forma transversal a todos los activos.

---

## Asignación de Probabilidad e Impacto

La siguiente tabla presenta el análisis de probabilidad e impacto para los 24 escenarios de riesgo identificados. La asignación se basa en los criterios definidos en la Etapa 1 y en la evidencia de los servicios de seguridad de AWS.

| ID | Escenario | Probabilidad | Justificación de probabilidad | Impacto | Justificación de impacto |
|---|---|---|---|---|---|
| R-01 | Fallo de AZ que degrada el portal | Probable | RDS sin Multi-AZ es punto único de fallo; el fallo de una AZ es un evento conocido aunque infrecuente | Alto | Interrupción prolongada del servicio público; el ALB redirige tráfico pero RDS no tiene failover |
| R-02 | DDoS contra el portal via ALB | Probable | Portal público sin WAF ni Shield Advanced; ataques DDoS son frecuentes contra sitios gubernamentales | Alto | Interrupción del acceso ciudadano a resoluciones y estado de causas |
| R-03 | Acceso no autorizado a EC2 que expone credencial RDS | Muy probable | Puertos 22/3389 abiertos a 0.0.0.0/0 sin controles compensatorios; superficie de ataque amplia | Crítico | Exposición de la credencial da acceso completo a la base de datos con PII sensible |
| R-04 | Defacement del portal web | Probable | Puertos abiertos + sin WAF + posibles vulnerabilidades sin parchear | Alto | Daño reputacional significativo para la institución |
| R-05 | Acceso no autorizado a RDS via credencial expuesta | Muy probable | Credencial en texto plano sin rotación; cualquier compromiso de EC2 la expone | Crítico | Acceso administrativo completo a datos personales sensibles de recurrentes |
| R-06 | Exfiltración masiva de PII de recurrentes | Probable | Requiere primero comprometer EC2 y obtener la credencial (cadena R-03→R-23→R-05) | Crítico | Exposición de datos de las categorías más protegidas por la Ley 29733 |
| R-07 | Pérdida de datos RDS sin backup verificado | Probable | Sin Multi-AZ y política de backups no documentada | Alto | Pérdida de datos jurisdiccionales y PII no recuperable inmediatamente |
| R-08 | Inyección SQL desde el portal web | Probable | RDS en subred privada pero sin WAF; depende de la sanitización de la aplicación | Crítico | Compromiso de datos jurisdiccionales y PII sensible |
| R-09 | Exposición pública de documentos S3 | Probable | Al menos un bucket sin Block Public Access | Alto | Exposición de documentos jurisdiccionales confidenciales |
| R-10 | Exfiltración de proyectos de resolución | Posible | Requiere acceso al bucket específico; políticas básicas existen | Crítico | Impacto político y de espionaje por acceso a resoluciones antes de publicación |
| R-11 | Alteración de resoluciones firmadas en S3 | Posible | Requiere acceso al bucket; sin versionado ni Object Lock configurado | Crítico | Invalidación del valor jurídico de resoluciones con fuerza vinculante |
| R-12 | Pérdida de sentencias históricas | Posible | Sin versionado, sin replicación cross-region documentada | Alto | Pérdida irreversible de sentencias digitalizadas desde 1996 |
| R-13 | Compromiso de función Lambda de firma | Posible | Lambda es servicio gestionado; requiere compromiso de credenciales IAM | Crítico | Firma de documentos no autorizados con apariencia de legitimidad |
| R-14 | Abuso del rol IAM de Lambda | Posible | Depende de la configuración del rol; no documentado si sigue mínimo privilegio | Alto | Acceso no autorizado a recursos (KMS, S3, RDS) |
| R-15 | Indisponibilidad de Lambda de firma | Poco probable | Lambda es servicio gestionado con alta disponibilidad | Medio | Bloqueo temporal del ciclo de firma de resoluciones |
| R-16 | Uso no autorizado de claves KMS | Poco probable | KMS es servicio gestionado con protecciones robustas | Crítico | Firma de documentos fraudulentos con apariencia institucional |
| R-17 | Eliminación de claves KMS | Poco probable | KMS tiene período de espera para eliminación (7-30 días) | Crítico | Invalidación de firmas existentes y futuras |
| R-18 | Modificación no autorizada de Security Groups | Posible | Requiere acceso IAM con permisos de modificación de red | Alto | Exposición de recursos internos a internet |
| R-19 | Ausencia de Flow Logs impide detección | Muy probable | No hay Flow Logs habilitados; la vulnerabilidad existe actualmente | Medio | Imposibilidad de detectar tráfico malicioso o realizar análisis forense |
| R-20 | Movimiento lateral desde VPN | Posible | Requiere compromiso previo de la red on-premise | Alto | Acceso no autorizado a recursos en la VPC |
| R-21 | Incidentes no detectados por falta de alarmas | Muy probable | CloudWatch sin alarmas configuradas; la vulnerabilidad existe actualmente | Alto | Ataques en curso pasan desapercibidos, amplificando el daño |
| R-22 | Eliminación de logs de CloudTrail | Posible | Requiere acceso IAM; logs sin protección Object Lock | Alto | Pérdida de capacidad de auditoría y reconstrucción de incidentes |
| R-23 | Credencial RDS en texto plano en EC2 | Muy probable | La vulnerabilidad existe actualmente; cualquier acceso a EC2 la expone | Crítico | Acceso administrativo completo a la base de datos |
| R-24 | Sin rotación de credencial comprometida | Muy probable | No hay rotación automática; credencial comprometida permanece válida indefinidamente | Alto | Uso prolongado de credencial comprometida sin detección |

---

## Cálculo del Nivel de Riesgo

El nivel de riesgo se determina combinando la probabilidad y el impacto según la matriz de evaluación de riesgos definida en la Etapa 1. La siguiente tabla resume el nivel de riesgo resultante para cada escenario:

| ID | Probabilidad | Impacto | Nivel de riesgo |
|---|---|---|---|
| R-01 | Probable | Alto | **Alto** |
| R-02 | Probable | Alto | **Alto** |
| R-03 | Muy probable | Crítico | **Crítico** |
| R-04 | Probable | Alto | **Alto** |
| R-05 | Muy probable | Crítico | **Crítico** |
| R-06 | Probable | Crítico | **Crítico** |
| R-07 | Probable | Alto | **Alto** |
| R-08 | Probable | Crítico | **Crítico** |
| R-09 | Probable | Alto | **Alto** |
| R-10 | Posible | Crítico | **Alto** |
| R-11 | Posible | Crítico | **Alto** |
| R-12 | Posible | Alto | **Medio** |
| R-13 | Posible | Crítico | **Alto** |
| R-14 | Posible | Alto | **Medio** |
| R-15 | Poco probable | Medio | **Bajo** |
| R-16 | Poco probable | Crítico | **Medio** |
| R-17 | Poco probable | Crítico | **Medio** |
| R-18 | Posible | Alto | **Medio** |
| R-19 | Muy probable | Medio | **Alto** |
| R-20 | Posible | Alto | **Medio** |
| R-21 | Muy probable | Alto | **Crítico** |
| R-22 | Posible | Alto | **Medio** |
| R-23 | Muy probable | Crítico | **Crítico** |
| R-24 | Muy probable | Alto | **Crítico** |

### Distribución de niveles de riesgo

| Nivel | Cantidad | Escenarios |
|---|---|---|
| Crítico | 7 | R-03, R-05, R-06, R-08, R-21, R-23, R-24 |
| Alto | 8 | R-01, R-02, R-04, R-07, R-09, R-10, R-11, R-13 |
| Medio | 7 | R-12, R-14, R-16, R-17, R-18, R-20, R-22 |
| Bajo | 1 | R-15 |
| **No evaluado** | 1 | R-19 (trazabilidad — no aplica directamente a la matriz C-I-D) |

Los escenarios de nivel Crítico y Alto representan el 65% del total de riesgos identificados, lo que confirma que la arquitectura actual presenta debilidades significativas que requieren tratamiento prioritario.
