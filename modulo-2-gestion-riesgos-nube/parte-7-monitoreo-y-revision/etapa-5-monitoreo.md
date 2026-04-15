# Etapa 5: Monitoreo y Revisión del Riesgo

## Proceso de Gestión de Riesgos según ISO/IEC 27005:2022

### Solución: Portal de Gestión Documental y Jurisdiccional — Tribunal de Control Constitucional

---

## Índice

- [Objetivo del Monitoreo y Revisión](#objetivo-del-monitoreo-y-revisión)
- [Servicios de AWS para el Monitoreo Continuo](#servicios-de-aws-para-el-monitoreo-continuo)
- [Plan de Monitoreo](#plan-de-monitoreo)
- [Indicadores Clave de Riesgo (KRIs)](#indicadores-clave-de-riesgo-kris)
- [Ciclo de Retroalimentación](#ciclo-de-retroalimentación)

---

## Objetivo del Monitoreo y Revisión

El monitoreo y revisión es una actividad **continua**, no puntual. Según lo definido en la Etapa 1, el proceso de gestión de riesgos se revisa semestralmente, anualmente, ante cambios significativos y después de cada incidente de seguridad.

Los objetivos del monitoreo son:

- **Detectar** cambios en el panorama de riesgos (nuevas amenazas, nuevas vulnerabilidades, cambios en la arquitectura).
- **Verificar** la efectividad de los controles implementados en la Etapa 3.
- **Identificar** nuevos riesgos que no existían al momento de la evaluación inicial.
- **Alimentar** el ciclo de retroalimentación que conecta el monitoreo con la reevaluación de riesgos.

---

## Servicios de AWS para el Monitoreo Continuo

### Detección de amenazas

| Servicio | Rol en el monitoreo | Riesgos que aborda |
|---|---|---|
| **Amazon GuardDuty** | Detección continua de amenazas: acceso no autorizado a RDS, exfiltración de datos de S3, actividad anómala en Lambda, movimiento lateral desde la VPN. Ingiere automáticamente CloudTrail management events, VPC Flow Logs y DNS logs. Ofrece planes de protección dedicados para S3, RDS, Lambda y EC2. Extended Threat Detection detecta ataques multi-etapa que abarcan múltiples recursos y tiempo. | R-03, R-05, R-06, R-10, R-14, R-20 |
| **Amazon CloudWatch (con alarmas)** | Detección activa de anomalías mediante alarmas sobre métricas clave: CPU, conexiones de red, errores de Lambda, eventos de RDS. Convierte el monitoreo pasivo actual (métricas cada 5 minutos sin alarmas) en un sistema activo de detección. | R-21 |

### Auditoría y trazabilidad

| Servicio | Rol en el monitoreo | Riesgos que aborda |
|---|---|---|
| **AWS CloudTrail (con protecciones)** | Auditoría protegida con validación de integridad de logs habilitada, S3 Object Lock en el bucket de logs para prevenir eliminación, y trail multi-región para cobertura completa. Estas protecciones adicionales aseguran la trazabilidad definida como objetivo de seguridad OS-05 en la Etapa 1. | R-22 |

### Monitoreo de configuración y conformidad

| Servicio | Rol en el monitoreo | Riesgos que aborda |
|---|---|---|
| **AWS Config** | Detección de cambios de configuración en tiempo real y evaluación continua de conformidad. Detecta modificaciones no autorizadas a Security Groups, cambios en cifrado de buckets, alteraciones en la configuración de RDS, y cualquier desviación de la configuración deseada. | R-18 |
| **Amazon Inspector** | Re-escaneo automático de instancias EC2 y funciones Lambda cuando se publican nuevos CVEs o se instalan paquetes. Mantiene actualizada la visibilidad de vulnerabilidades técnicas. | R-03, R-04, R-13 |
| **IAM Access Analyzer** | Monitoreo continuo de políticas IAM para detectar cambios que introduzcan accesos excesivos o no intencionados. Detecta si alguien modifica un rol IAM para otorgar permisos más amplios de lo necesario. | R-14, R-16, R-18 |
| **Amazon Macie** | Monitoreo continuo de la postura de seguridad de buckets S3 y alertas ante cambios en configuración de acceso. Detecta si un bucket con resoluciones firmadas se vuelve accesible públicamente. | R-09, R-10 |

### Investigación post-incidente

| Servicio | Rol en el monitoreo | Riesgos que aborda |
|---|---|---|
| **Amazon Detective** | Investigación de hallazgos de seguridad mediante machine learning, análisis estadístico y teoría de grafos. Soporta triage (determinar si es verdadero positivo), scoping (determinar alcance y origen del ataque), y response (definir acciones de contención). Se integra con GuardDuty e Inspector. | Cadena R-03→R-23→R-05→R-06, R-20 |

---

## Plan de Monitoreo

### Monitoreo continuo (automatizado)

| Actividad | Servicio | Frecuencia | Responsable |
|---|---|---|---|
| Detección de amenazas en tiempo real | GuardDuty | Continuo | Automático |
| Evaluación de conformidad de configuración | Config | Continuo | Automático |
| Escaneo de vulnerabilidades | Inspector | Continuo (ante nuevos CVEs) | Automático |
| Descubrimiento de datos sensibles | Macie | Continuo | Automático |
| Consolidación de hallazgos | Security Hub | Continuo | Automático |
| Notificación de hallazgos críticos | EventBridge + SNS | Ante cada hallazgo CRITICAL/HIGH | Automático |
| Registro de auditoría | CloudTrail | Continuo | Automático |

### Revisiones periódicas (manuales)

| Tipo de revisión | Frecuencia | Alcance | Responsable |
|---|---|---|---|
| Revisión integral del análisis de riesgos | Semestral | Reevaluación completa de los 24 escenarios, verificación de efectividad de controles | Jefe de TI |
| Revisión del contexto y criterios | Anual | Actualización del contexto externo e interno, criterios de riesgo | Jefe de TI con validación del Pleno |
| Revisión por cambio significativo | Ante cada evento disparador | Reevaluación de riesgos afectados | Jefe de TI |
| Revisión post-incidente | Después de cada incidente | Análisis del incidente, reevaluación de riesgos relacionados | Jefe de TI |

---

## Indicadores Clave de Riesgo (KRIs)

Los siguientes indicadores permiten medir la efectividad de los controles implementados y detectar cambios en el nivel de riesgo:

| KRI | Fuente | Umbral de alerta | Riesgos relacionados |
|---|---|---|---|
| Número de hallazgos CRITICAL/HIGH en Security Hub | Security Hub | > 0 nuevos hallazgos CRITICAL | Transversal |
| Security score FSBP | Security Hub | < 80% | Transversal |
| Número de recursos no conformes en Config | Config | Incremento respecto a la línea base | R-18 |
| Número de CVEs críticos en Inspector | Inspector | > 0 CVEs con CVSS ≥ 9.0 | R-03, R-04, R-13 |
| Número de buckets con PII expuesta | Macie | > 0 buckets con acceso público y PII | R-09, R-10 |
| Hallazgos de GuardDuty de alta severidad | GuardDuty | > 0 hallazgos HIGH/CRITICAL | R-05, R-06, R-20 |
| Tiempo de rotación de secretos | Secrets Manager | > 90 días sin rotación | R-23, R-24 |
| Puntos de recuperación de backup | AWS Backup | 0 puntos de recuperación en últimas 24h | R-07 |
| Intentos de eliminación de objetos protegidos | S3 Object Lock (CloudTrail) | > 0 intentos | R-11 |
| Reglas WAF activadas (bloqueos) | WAF | Incremento anómalo de bloqueos | R-02, R-04, R-08 |

---

## Ciclo de Retroalimentación

El monitoreo y revisión cierra el ciclo del proceso de gestión de riesgos, conectando la detección de nuevos hallazgos con la reevaluación de riesgos:

```
                    ┌─────────────────────────────────────────┐
                    │                                         │
                    ▼                                         │
            ┌──────────────┐                                  │
            │   Etapa 1    │                                  │
            │   Contexto   │                                  │
            └──────┬───────┘                                  │
                   │                                          │
                   ▼                                          │
            ┌──────────────┐                                  │
            │   Etapa 2    │                                  │
            │  Evaluación  │◀─── Revisión extraordinaria ─────┤
            └──────┬───────┘                                  │
                   │                                          │
                   ▼                                          │
            ┌──────────────┐                                  │
            │   Etapa 3    │                                  │
            │ Tratamiento  │                                  │
            └──────┬───────┘                                  │
                   │                                          │
                   ▼                                          │
            ┌──────────────┐                                  │
            │   Etapa 4    │                                  │
            │ Comunicación │                                  │
            └──────┬───────┘                                  │
                   │                                          │
                   ▼                                          │
            ┌──────────────┐                                  │
            │   Etapa 5    │──── Nuevo hallazgo ──────────────┘
            │  Monitoreo   │
            └──────────────┘
```

### Eventos que disparan reevaluación

Cuando el monitoreo detecta un evento significativo, se activa una **revisión extraordinaria** que vuelve a la Etapa 2 (Evaluación de Riesgos):

| Evento detectado | Servicio que detecta | Acción de reevaluación |
|---|---|---|
| Nuevo hallazgo CRITICAL en GuardDuty | GuardDuty → Security Hub → EventBridge | Reevaluar riesgos R-03, R-05, R-06, R-20 |
| Nuevo CVE crítico en EC2 o Lambda | Inspector | Reevaluar riesgos R-03, R-04, R-13 |
| Cambio no autorizado en Security Groups | Config | Reevaluar riesgo R-18 |
| Bucket S3 con PII se vuelve público | Macie | Reevaluar riesgos R-09, R-10 |
| Intento de eliminación de objeto protegido | CloudTrail (S3 Object Lock) | Reevaluar riesgo R-11 |
| Fallo en rotación de secreto | Secrets Manager (CloudWatch) | Reevaluar riesgos R-23, R-24 |

### Frecuencia de revisión (recordatorio de la Etapa 1)

- **Semestral**: revisión integral de todos los riesgos.
- **Anual**: revisión del contexto y criterios de riesgo.
- **Ante cada evento disparador**: revisión extraordinaria de riesgos afectados.
- **Post-incidente**: análisis del incidente y reevaluación de riesgos relacionados.

La frecuencia semestral se justifica porque la institución maneja datos personales sensibles de las categorías más protegidas y documentos con valor jurídico vinculante, y la arquitectura actual presenta debilidades conocidas que requieren seguimiento cercano.
