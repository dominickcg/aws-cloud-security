# Referencia de la Cloud Controls Matrix (CCM) v4

Material de referencia para la **Etapa 3 — Tratamiento de Riesgos** del proceso de gestión de riesgos según ISO/IEC 27005:2022.

Utilice esta referencia para mapear los controles de AWS implementados durante el tratamiento de riesgos contra los dominios de la Cloud Controls Matrix (CCM) v4 de la Cloud Security Alliance (CSA).

---

## Sobre la CCM v4

La Cloud Controls Matrix (CCM) v4 de la CSA define 197 controles de seguridad organizados en 17 dominios, diseñados específicamente para entornos de computación en nube. Su incorporación como marco complementario a ISO 27001 se justifica porque:

- La arquitectura del tribunal está desplegada íntegramente en AWS, lo que requiere controles nativos de nube que ISO 27001 no cubre con la misma granularidad.
- La CCM distingue explícitamente la responsabilidad entre el proveedor de nube (CSP) y el cliente (CSC) para cada control, alineándose con el modelo de responsabilidad compartida de AWS.
- La CCM se mapea contra más de 40 regulaciones y estándares globales (incluyendo ISO 27001, NIST 800-53, COBIT, PCI DSS), lo que facilita la trazabilidad cruzada.

---

## Tabla 1: Dominios CCM v4 Relevantes para la Solución del Tribunal

| Dominio CCM | Código | Relevancia para la solución del Tribunal | Riesgos relacionados |
|---|:---:|---|---|
| Identity and Access Management | IAM | Control de acceso a recursos AWS, gestión de roles IAM de EC2 y Lambda, principio de mínimo privilegio, protección de credenciales | R-03, R-05, R-14, R-23, R-24 |
| Data Security and Privacy Lifecycle Management | DSP | Protección de datos personales sensibles de recurrentes (Ley 29733), clasificación de datos, gestión del ciclo de vida de documentos jurisdiccionales | R-05, R-06, R-09, R-10 |
| Application & Interface Security | AIS | Seguridad del portal web ciudadano, protección de APIs, diseño seguro de la aplicación que interactúa con RDS y S3 | R-04, R-08 |
| Infrastructure and Virtualization Security | IVS | Seguridad de la VPC, subredes, Security Groups, Internet Gateway, VPN sitio a sitio | R-01, R-02, R-18, R-19, R-20 |
| Business Continuity Management and Operational Resilience | BCR | Resiliencia de la arquitectura (EC2 en misma AZ, RDS sin Multi-AZ), estrategias de backup y recuperación ante desastres | R-01, R-07, R-12, R-15 |
| Logging and Monitoring | LOG | CloudTrail, CloudWatch, detección de incidentes, protección de logs de auditoría | R-21, R-22 |
| Security Incident Management, E-Discovery, and Cloud Forensics | SEF | Procedimientos de respuesta a incidentes, investigación forense, gestión de incidentes de seguridad | R-06, R-20, cadena R-03→R-23→R-05→R-06 |
| Governance, Risk Management and Compliance | GRC | Marco de gobernanza de riesgos, cumplimiento regulatorio (Ley 29733, Ley 27269), gestión de responsabilidades compartidas con AWS | Transversal |
| Change Control and Configuration Management | CCC | Gestión de cambios en Security Groups, tablas de enrutamiento, configuración de RDS, código de Lambda | R-13, R-18 |
| Cryptography, Encryption & Key Management | CEK | Protección de claves KMS, cifrado de datos en reposo y tránsito, gestión del ciclo de vida de claves de firma digital | R-16, R-17 |
| Threat and Vulnerability Management | TVM | Gestión de vulnerabilidades en EC2 y Lambda, parcheo de seguridad, escaneo continuo | R-03, R-04, R-13 |

---

## Tabla 2: Mapeo Servicio AWS → Dominio CCM → Riesgo Tratado

| Servicio AWS | Dominios CCM que cubre | Riesgos que trata | Mecanismo de tratamiento |
|---|---|---|---|
| AWS Secrets Manager | IAM, DSP | R-03, R-05, R-23, R-24 | Reemplaza la contraseña en texto plano en EC2 por un secreto gestionado, cifrado con KMS, con rotación automática y auditoría de acceso |
| AWS WAF | AIS, IVS | R-02, R-04, R-08 | Filtra tráfico malicioso antes de que llegue a las instancias EC2: detección de inyección SQL, cross-site scripting, y reglas gestionadas contra amenazas conocidas |
| S3 Object Lock | DSP, BCR | R-11, R-12 | Protección WORM para resoluciones firmadas (modo Compliance: inmutabilidad absoluta), garantizando que una resolución firmada no pueda ser alterada ni eliminada |
| AWS Backup | BCR | R-07, R-12 | Backups automatizados de RDS con políticas de retención, habilitando recuperación ante desastres y pérdida de datos |
| AWS Shield | IVS | R-02 | Protección contra DDoS. Shield Standard (incluido sin costo) protege contra ataques volumétricos en el ALB |
| AWS Systems Manager Patch Manager | TVM, CCC | R-03, R-04 | Automatiza el parcheo de seguridad de las instancias EC2, cerrando vulnerabilidades conocidas del sistema operativo |
| VPC Flow Logs | IVS, LOG | R-19 | Habilita el registro de tráfico IP en la VPC para detección de anomalías y análisis forense |
| Amazon EventBridge | LOG, SEF | R-21 | Automatiza la respuesta a incidentes enrutando eventos de seguridad de GuardDuty y Security Hub hacia tópicos SNS |

---

## Tabla 3: Dominios CCM sin Cobertura Actual

Los siguientes dominios de la CCM aplican a la solución del tribunal pero **no tienen controles implementados actualmente** en la arquitectura, lo que representa gaps que deben considerarse en el plan de tratamiento:

| Dominio CCM | Código | Gap identificado | Recomendación |
|---|:---:|---|---|
| Application & Interface Security | AIS | No se documenta si la aplicación del portal web implementa prácticas de desarrollo seguro, validación de entradas, o pruebas de seguridad (SAST/DAST) | Implementar revisión de código seguro y pruebas de seguridad de aplicación |
| Change Control and Configuration Management | CCC | No se documenta un proceso formal de gestión de cambios para la infraestructura AWS | Establecer proceso de gestión de cambios con aprobaciones y registro de modificaciones |
| Cryptography, Encryption & Key Management | CEK | Las claves KMS existen pero no se documenta la política de clave, la separación de roles, ni el período de espera para eliminación | Documentar y formalizar la política de gestión de claves KMS |
| Security Incident Management, E-Discovery, and Cloud Forensics | SEF | No se documenta un plan de respuesta a incidentes de seguridad | Desarrollar y documentar un plan de respuesta a incidentes con roles, procedimientos y escalamiento |
| Governance, Risk Management and Compliance | GRC | Las políticas de seguridad están "inferidas de la arquitectura" según la Etapa 1, lo que indica ausencia de políticas formales documentadas | Formalizar y documentar las políticas de seguridad de la información |

---

## Guía de Uso

1. Después de implementar cada control de tratamiento en la Parte 5 del laboratorio, consulte la **Tabla 2** para identificar los dominios CCM que el servicio AWS cubre.
2. Complete la tabla de mapeo servicio → dominio CCM → riesgo tratado en su ejercicio.
3. Revise la **Tabla 3** para identificar los gaps de cobertura que deben considerarse en futuras iteraciones del plan de tratamiento.

> **Nota**: La CCM v4 complementa los controles del Anexo A de ISO 27001. Ambos marcos se utilizan conjuntamente para asegurar una cobertura integral de los riesgos identificados en la arquitectura del tribunal.

Adicionalmente, ISO/IEC 27017:2015 proporciona una segunda dimensión de mapeo normativo con 7 controles CLD específicos para entornos de nube, cubriendo aspectos como la segregación de entornos virtuales, el endurecimiento de máquinas virtuales y el monitoreo de servicios en la nube. El material de referencia [`referencia-iso27017.md`](referencia-iso27017.md) complementa esta referencia CCM, permitiendo una trazabilidad cruzada entre los servicios AWS implementados, los dominios CCM v4 y los controles CLD de ISO 27017.

---

*Fuente: Etapa 3 — Tratamiento de Riesgos, sección 3.2 (Mapeo de controles con la Cloud Controls Matrix v4 de la CSA)*
