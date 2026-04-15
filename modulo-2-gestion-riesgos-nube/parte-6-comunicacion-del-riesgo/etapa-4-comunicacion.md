# Etapa 4: Comunicación y Consulta del Riesgo

## Proceso de Gestión de Riesgos según ISO/IEC 27005:2022

### Solución: Portal de Gestión Documental y Jurisdiccional — Tribunal de Control Constitucional

---

## Índice

- [Objetivo de la Comunicación del Riesgo](#objetivo-de-la-comunicación-del-riesgo)
- [Partes Interesadas y Canales de Comunicación](#partes-interesadas-y-canales-de-comunicación)
- [Servicios de AWS como Canales de Comunicación](#servicios-de-aws-como-canales-de-comunicación)
- [Plan de Comunicación](#plan-de-comunicación)
- [Pipeline de Notificación Automática](#pipeline-de-notificación-automática)

---

## Objetivo de la Comunicación del Riesgo

La comunicación del riesgo es una actividad **transversal** a todo el proceso de gestión de riesgos. No es una etapa aislada que ocurre al final, sino un proceso continuo que acompaña cada etapa del ciclo. Su objetivo es asegurar que:

- Las partes interesadas relevantes reciban información oportuna sobre los riesgos identificados, su nivel y su tratamiento.
- El propietario de riesgo (Jefe de la Oficina de TI) pueda tomar decisiones informadas sobre el tratamiento.
- Los riesgos clasificados como "Inaceptable" se escalen al Pleno del Tribunal cuando requieran decisiones presupuestarias significativas.
- Los hallazgos de seguridad detectados por los servicios de AWS se comuniquen automáticamente a los responsables.

---

## Partes Interesadas y Canales de Comunicación

| Parte interesada | Rol en la gestión de riesgos | Información que necesita | Canal de comunicación |
|---|---|---|---|
| **Jefe de la Oficina de TI** (propietario de riesgo) | Aprueba evaluación, plan de tratamiento y riesgos residuales | Todos los hallazgos de seguridad, niveles de riesgo, estado de controles | Notificación automática por email (SNS), dashboard de Security Hub, informes periódicos |
| **Pleno del Tribunal** | Aprueba decisiones presupuestarias y cambios en procesos jurisdiccionales | Riesgos Inaceptables que requieren inversión significativa, incidentes de seguridad graves | Informe ejecutivo del propietario de riesgo, escalamiento formal |
| **Equipo operativo de TI** | Implementa controles y responde a incidentes | Hallazgos técnicos detallados, instrucciones de remediación, alertas operativas | Notificación automática por email (SNS), consola de AWS, tickets de trabajo |
| **Autoridad Nacional de Protección de Datos** | Supervisa cumplimiento de la Ley 29733 | Incidentes que involucren datos personales sensibles | Notificación formal según plazos legales |
| **Ciudadanía** | Usuarios del portal web | Interrupciones planificadas del servicio, incidentes que afecten la disponibilidad | Portal web, comunicados institucionales |

---

## Servicios de AWS como Canales de Comunicación

### Amazon EventBridge

Orquesta la notificación automática de hallazgos de seguridad, conectando la detección con la acción y la comunicación a las partes interesadas. EventBridge:

- Enruta eventos de GuardDuty, Security Hub, Inspector, Macie y otros servicios hacia destinos como funciones Lambda, tópicos SNS, colas SQS o Step Functions.
- Permite definir reglas que filtran eventos por severidad o tipo, asegurando que solo los hallazgos relevantes lleguen a cada destinatario.
- Actúa como el "bus de eventos" central que conecta la detección de riesgos con la comunicación automática.

### Amazon SNS

Canal de notificación por email/SMS al propietario de riesgo y, para riesgos que requieren escalamiento, al Pleno del Tribunal. En combinación con EventBridge, permite que los hallazgos de seguridad generen notificaciones automáticas diferenciadas por severidad:

| Severidad del hallazgo | Destinatario | Acción esperada |
|---|---|---|
| CRITICAL | Jefe de TI + Pleno del Tribunal | Respuesta inmediata, posible revisión extraordinaria |
| HIGH | Jefe de TI | Evaluación y tratamiento prioritario |
| MEDIUM | Equipo operativo de TI | Monitoreo y tratamiento planificado |
| LOW | Registro en logs | Revisión en la próxima revisión periódica |

---

## Plan de Comunicación

### Comunicación periódica

| Tipo de comunicación | Frecuencia | Responsable | Destinatario | Contenido |
|---|---|---|---|---|
| Informe de estado de riesgos | Semestral | Jefe de TI | Pleno del Tribunal | Resumen de riesgos, estado de controles, riesgos residuales, recomendaciones |
| Reporte de hallazgos de seguridad | Mensual | Equipo operativo | Jefe de TI | Hallazgos de Inspector, Config, Macie, GuardDuty; tendencias; acciones tomadas |
| Dashboard de Security Hub | Continuo | Automático (AWS) | Jefe de TI, equipo operativo | Security score, hallazgos activos, tendencias de conformidad |

### Comunicación por evento

| Evento disparador | Destinatario | Canal | Tiempo de respuesta |
|---|---|---|---|
| Hallazgo CRITICAL en Security Hub | Jefe de TI | Email automático (EventBridge → SNS) | Inmediato |
| Hallazgo HIGH en Security Hub | Jefe de TI | Email automático (EventBridge → SNS) | Inmediato |
| Incidente de seguridad confirmado | Jefe de TI + Pleno | Escalamiento formal + email | < 1 hora |
| Brecha de datos personales | Jefe de TI + Pleno + Autoridad de Datos | Notificación formal | Según plazos legales |
| Cambio significativo en la arquitectura | Equipo operativo | Reunión + documentación | Antes del cambio |

---

## Pipeline de Notificación Automática

El pipeline de notificación automática implementa la comunicación del riesgo como un flujo continuo:

```
Detección                    Enrutamiento              Notificación
┌─────────────┐             ┌──────────────┐          ┌─────────────┐
│ GuardDuty   │──────┐      │              │          │             │
│ Inspector   │──────┤      │  EventBridge │────────▶ │  SNS Topic  │────▶ Email
│ Macie       │──────┼─────▶│  (regla de   │          │  (seguridad)│
│ Config      │──────┤      │   filtrado)  │          │             │
│ Security Hub│──────┘      │              │          │             │
└─────────────┘             └──────────────┘          └─────────────┘
```

**Flujo**:
1. Los servicios de seguridad de AWS detectan hallazgos y los envían a Security Hub.
2. Security Hub consolida y normaliza los hallazgos con severidad asignada.
3. EventBridge captura los eventos de Security Hub que coinciden con la regla de filtrado (severidad CRITICAL o HIGH).
4. EventBridge enruta los eventos al tópico SNS configurado.
5. SNS envía la notificación por email al propietario de riesgo.

Este pipeline implementa la comunicación automática del riesgo definida en ISO 27005:2022, asegurando que los hallazgos de seguridad relevantes lleguen a las partes interesadas sin intervención manual.
