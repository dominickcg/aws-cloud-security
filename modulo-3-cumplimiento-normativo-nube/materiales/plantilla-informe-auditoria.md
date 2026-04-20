# Informe de Auditoría de Cumplimiento Normativo

Esta plantilla proporciona la estructura para documentar los hallazgos de una auditoría de cumplimiento normativo sobre infraestructura en la nube. Complete cada sección con la información correspondiente a su evaluación. Los campos entre corchetes `[texto]` son marcadores que debe reemplazar con los datos reales de su auditoría.

---

## 1. Datos de la Entidad

| Campo | Valor |
|-------|-------|
| **Nombre de la entidad** | [Nombre de la entidad pública] |
| **Responsable de la auditoría** | [Nombre completo del auditor responsable] |
| **Fecha de la auditoría** | [DD/MM/AAAA] |
| **Período auditado** | [Fecha inicio] — [Fecha fin] |

---

## 2. Alcance de la Auditoría

| Campo | Descripción |
|-------|-------------|
| **Infraestructura evaluada** | [Descripción de los recursos AWS evaluados, por ejemplo: buckets S3, usuarios IAM, trails de CloudTrail] |
| **Servicios AWS involucrados** | [Lista de servicios: S3, IAM, CloudTrail, AWS Config, Security Hub, Audit Manager] |
| **Descripción del alcance** | [Descripción general del alcance de la auditoría, por ejemplo: evaluación de controles de seguridad y protección de datos personales en la infraestructura de nube de la entidad] |

---

## 3. Marco Normativo Aplicable

| # | Regulación | Artículos/Lineamientos Específicos |
|---|-----------|-------------------------------------|
| 1 | Ley 29733 — Ley de Protección de Datos Personales | [Art. 5.2, Art. 5.3, Art. 5.5, Art. 5.6, Art. 5.7] |
| 2 | Lineamientos de Seguridad Digital (SeGDi) | [Certificaciones ISO, cifrado con claves gestionadas (KMS), gestión de identidad] |
| 3 | NTP-ISO/IEC 27001 | [Controles aplicables del Anexo A] |

---

## 4. Hallazgos

### 4.1 Conformidades

Controles que cumplen con los requerimientos normativos evaluados.

| Control | Recurso | Evidencia |
|---------|---------|-----------|
| Certificaciones ISO del proveedor (27001, 27017, 27018) | AWS Artifact | [Captura de pantalla del informe SOC 2 / ISO en Artifact] |
| Trail de auditoría activo | trail-cumplimiento-{nombre-participante} | [Estado IsLogging: true verificado en consola de CloudTrail] |
| [Control evaluado] | [Recurso AWS específico] | [Descripción de la evidencia recopilada] |

### 4.2 No Conformidades

Controles que no cumplen con los requerimientos normativos y requieren acción correctiva.

| Control | Recurso | Severidad | Acción Correctiva |
|---------|---------|-----------|-------------------|
| Cifrado con claves gestionadas (Lineamientos SeGDi — KMS) | datos-personales-{nombre-participante} | Alta | [Cambiar cifrado de SSE-S3 a SSE-KMS con clave `aws/s3`] |
| Block Public Access (Art. 5.5 Ley 29733) | documentos-entidad-{nombre-participante} | Alta | [Habilitar Block Public Access en todas las opciones] |
| [Control no conforme] | [Recurso AWS específico] | [Alta/Media/Baja] | [Descripción de la acción correctiva requerida] |

### 4.3 Observaciones

Hallazgos que no constituyen no conformidades pero se registran como oportunidades de mejora.

| Observación | Recomendación |
|-------------|---------------|
| Usuario IAM sin MFA habilitado (Lineamientos SeGDi — Identidad) | [Implementar política de MFA obligatorio para todos los usuarios con acceso a consola] |
| [Descripción de la observación] | [Recomendación de mejora] |

---

## 5. Acciones de Remediación

Plan de acciones correctivas para las no conformidades identificadas.

| No Conformidad | Acción | Responsable | Fecha Límite | Verificación |
|----------------|--------|-------------|--------------|--------------|
| Cifrado en reposo — datos-personales | Habilitar SSE-KMS (clave `aws/s3`) | [Nombre del responsable] | [DD/MM/AAAA] | [Regla Config: s3-default-encryption-kms → Conforme] |
| Block Public Access — documentos-entidad | Habilitar Block Public Access | [Nombre del responsable] | [DD/MM/AAAA] | [Regla Config: s3-bucket-level-public-access-prohibited → Conforme] |
| [No conformidad identificada] | [Acción correctiva específica] | [Nombre del responsable] | [DD/MM/AAAA] | [Método de verificación del cumplimiento] |

---

## 6. Conclusiones

**Resumen de la auditoría:**

[Resumen ejecutivo de los hallazgos principales, indicando el número total de controles evaluados, conformidades, no conformidades y observaciones identificadas durante la auditoría.]

**Estado general de cumplimiento:**

[Indicar el nivel de cumplimiento general de la entidad. Por ejemplo: "La entidad presenta un nivel de cumplimiento parcial. Se identificaron N no conformidades que requieren remediación inmediata para cumplir con la Ley 29733 y los Lineamientos SeGDi."]

**Recomendaciones generales:**

- [Recomendación 1: por ejemplo, implementar cifrado en reposo en todos los buckets que almacenen datos personales]
- [Recomendación 2: por ejemplo, establecer un proceso de monitoreo continuo con AWS Config y Security Hub]
- [Recomendación 3: por ejemplo, documentar el procedimiento de notificación a la ANPD dentro de las 48 horas establecidas por la actualización 2024]

---

*Documento generado como parte del laboratorio de Auditoría de Cumplimiento Normativo en AWS.*
