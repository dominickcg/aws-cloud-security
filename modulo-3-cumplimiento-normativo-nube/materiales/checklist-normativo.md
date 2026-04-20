# Checklist de Cumplimiento Normativo

Este checklist mapea los requerimientos normativos peruanos aplicables a servicios en la nube con los servicios de AWS que permiten verificar su cumplimiento. Utilícelo como referencia durante el laboratorio para identificar qué control normativo se está evaluando en cada parte y cuál es el estado esperado antes y después de la remediación.

---

## Tabla de Mapeo Normativo

| # | Referencia Normativa | Requerimiento | Servicio AWS | Regla/Control | Estado Inicial | Estado Final | Parte |
|---|---------------------|---------------|--------------|---------------|----------------|--------------|-------|
| 1 | Lineamientos SeGDi — Certificaciones | Certificaciones ISO (27001, 27017, 27018) del proveedor de servicios en la nube | AWS Artifact | Consulta de informes de cumplimiento | Conforme | Conforme | 1 |
| 2 | Lineamientos SeGDi — Cifrado | Cifrado con claves gestionadas por la organización (KMS) para datos personales en la nube | AWS Config | s3-default-encryption-kms | No Conforme | Conforme | 1,3 |
| 3 | Art. 5.2 Ley 29733 | Cifrado de datos personales con control organizacional de claves | AWS Config | s3-default-encryption-kms | No Conforme | Conforme | 3 |
| 4 | Art. 5.3 Ley 29733 | Verificación previa del cumplimiento del proveedor de servicios en la nube | AWS Artifact / Informe de auditoría | Revisión de certificaciones y reportes de auditoría | Conforme | Conforme | 1,4 |
| 5 | Art. 5.5 Ley 29733 | Medidas técnicas de protección contra acceso no autorizado a datos personales | AWS Config | s3-bucket-level-public-access-prohibited | No Conforme | Conforme | 1,3 |
| 6 | Art. 5.6 Ley 29733 | Mecanismos de comunicación de violaciones de seguridad | AWS CloudTrail | Trail activo | Conforme | Conforme | 1 |
| 7 | Art. 5.7 Ley 29733 | Derechos de los ciudadanos sobre sus datos personales (acceso, rectificación, cancelación) | CloudTrail / Informe | Trazabilidad de acceso y modificaciones | Conforme | Conforme | 4 |
| 8 | Lineamientos SeGDi — Identidad | Gestión de identidad y control de acceso con autenticación multifactor | AWS Config | iam-user-mfa-enabled | No Conforme | N/A (no se remedia) | 1 |
| 9 | Actualización 2024 Ley 29733 | Notificación a la ANPD en un plazo máximo de 48 horas ante incidentes de seguridad | CloudTrail | Trazabilidad de incidentes | Conforme | Conforme | 4 |

---

## Notas

- **Estado Inicial**: Refleja el estado de cumplimiento después del despliegue de la plantilla de CloudFormation (infraestructura intencionalmente no conforme). Los recursos marcados como "No Conforme" fueron desplegados sin las configuraciones de seguridad requeridas por la normativa.

- **Estado Final**: Refleja el estado de cumplimiento después de ejecutar las acciones de remediación en la Parte 3 del laboratorio. Los controles remediados pasan de "No Conforme" a "Conforme".

- **N/A (no se remedia)**: Indica que la no conformidad es detectada y documentada durante la evaluación, pero no se remedia dentro del alcance de este laboratorio. Se registra como observación en el informe de auditoría.

- **Ciclo de auditoría**: Este checklist sigue el ciclo completo de auditoría de cumplimiento implementado en el laboratorio:
  1. **Marco** (Parte 1): Establecimiento del marco normativo y configuración de controles de evaluación
  2. **Evaluación** (Parte 2): Evaluación automatizada del estado de cumplimiento
  3. **Remediación** (Parte 3): Corrección de no conformidades y generación de evidencia
  4. **Trazabilidad** (Parte 4): Registro de acciones, notificación y elaboración del informe de auditoría
