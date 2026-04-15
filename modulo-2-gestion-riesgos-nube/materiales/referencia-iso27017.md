# Referencia de Controles CLD — ISO/IEC 27017:2015

Material de referencia para las **Etapas 2 y 3 — Identificación y Tratamiento de Riesgos** del proceso de gestión de riesgos según ISO/IEC 27005:2022.

Utilice esta referencia para identificar controles de seguridad específicos para entornos de nube y mapear los servicios AWS implementados durante el tratamiento de riesgos contra los controles CLD de ISO/IEC 27017:2015.

---

## Sobre ISO/IEC 27017:2015

ISO/IEC 27017:2015 es un código de práctica que proporciona directrices para controles de seguridad de la información aplicables a la provisión y uso de servicios en la nube. Su relación con otros estándares de la familia ISO 27000 es la siguiente:

- **Extiende ISO/IEC 27002**: toma los controles existentes de ISO 27002 y añade guía de implementación específica para entornos de nube, tanto para el proveedor de servicios en la nube (CSP) como para el cliente (CSC).
- **Complementa ISO/IEC 27001**: las organizaciones certificadas en ISO 27001 pueden utilizar ISO 27017 para fortalecer su Sistema de Gestión de Seguridad de la Información (SGSI) con controles específicos de nube.
- **Introduce 7 controles CLD nuevos**: además de la guía adicional para los controles existentes de ISO 27002, ISO 27017 define 7 controles completamente nuevos (identificados con el prefijo CLD) que abordan riesgos exclusivos de los entornos de computación en la nube.

La incorporación de ISO 27017 como marco complementario se justifica porque:

- La arquitectura del tribunal está desplegada íntegramente en AWS, lo que requiere controles que aborden riesgos específicos de la nube que ISO 27001 no cubre con la misma especificidad.
- ISO 27017 distingue explícitamente las responsabilidades entre el CSP y el CSC para cada control, alineándose con el modelo de responsabilidad compartida de AWS.
- Los 7 controles CLD cubren áreas críticas como la segregación de entornos virtuales, el endurecimiento de máquinas virtuales y el monitoreo de servicios en la nube, todas relevantes para la arquitectura del tribunal.

---

## Tabla 1: Resumen de los 7 Controles CLD

| Identificador | Nombre | Objetivo |
|---|---|---|
| CLD.6.3.1 | Shared Roles and Responsibilities | Documentar y comunicar la división de responsabilidades de seguridad entre el CSP y el CSC |
| CLD.8.1.5 | Removal of Cloud Service Customer Assets | Establecer procedimientos para el retorno o eliminación segura de activos del CSC al terminar el servicio en la nube |
| CLD.9.5.1 | Segregation in Virtual Computing Environments | Garantizar el aislamiento lógico adecuado entre entornos virtuales de diferentes clientes o servicios |
| CLD.9.5.2 | Virtual Machine Hardening | Definir baselines de configuración segura para máquinas virtuales en entornos de nube |
| CLD.12.1.5 | Administrator's Operational Security | Asegurar las cuentas y operaciones administrativas privilegiadas en entornos de nube |
| CLD.12.4.5 | Monitoring of Cloud Services | Establecer mecanismos de monitoreo de servicios en la nube tanto por el CSP como por el CSC |
| CLD.13.1.4 | Alignment of Security Management for Virtual and Physical Networks | Garantizar la consistencia entre las políticas de seguridad de redes virtuales y físicas |

---

## Detalle de Controles CLD

### CLD.6.3.1 — Shared Roles and Responsibilities

**Objetivo**: Documentar y comunicar de forma clara la división de responsabilidades de seguridad de la información entre el proveedor de servicios en la nube (CSP) y el cliente de servicios en la nube (CSC), asegurando que no existan brechas ni superposiciones en la cobertura de seguridad.

**Responsabilidades**:
- **CSP (AWS)**: Publicar y mantener documentación clara sobre las responsabilidades de seguridad que asume (infraestructura física, hipervisor, red global, servicios gestionados). Proporcionar el modelo de responsabilidad compartida como referencia.
- **CSC (Tribunal)**: Identificar, documentar y formalizar las responsabilidades de seguridad que le corresponden para cada servicio utilizado. Crear y mantener una matriz RACI que refleje la división de responsabilidades para cada componente de la arquitectura.

**Relevancia para la arquitectura del tribunal**: Este control es transversal a toda la arquitectura. El tribunal utiliza servicios con diferentes niveles de responsabilidad compartida — desde EC2 (IaaS, donde el CSC gestiona el sistema operativo y las aplicaciones) hasta Lambda (serverless, donde AWS gestiona la infraestructura completa). La ausencia de una matriz RACI formal representa un gap que dificulta la rendición de cuentas y la auditoría de seguridad.

**Componentes afectados**: EC2, RDS, S3, Lambda, KMS, VPC.

**Escenarios de riesgo relacionados**: Transversal — aplica a todos los escenarios de riesgo identificados (R-01 a R-24).

---

### CLD.8.1.5 — Removal of Cloud Service Customer Assets

**Objetivo**: Establecer procedimientos claros para el retorno, transferencia o eliminación segura de los activos del CSC cuando se termina el contrato con el CSP o se migra a otro proveedor, garantizando que no queden datos residuales en la infraestructura del CSP.

**Responsabilidades**:
- **CSP (AWS)**: Proporcionar mecanismos para la exportación de datos (S3 Transfer, Database Migration Service), garantizar la eliminación segura de datos en medios de almacenamiento retirados, y documentar los procedimientos de eliminación de datos.
- **CSC (Tribunal)**: Definir y documentar un procedimiento de offboarding de nube que incluya la exportación de resoluciones, sentencias y datos de recurrentes, la verificación de eliminación completa, y el cumplimiento de los períodos de retención legal antes de la eliminación.

**Relevancia para la arquitectura del tribunal**: El tribunal almacena resoluciones firmadas digitalmente en S3 y datos personales de recurrentes en RDS. Estos activos están sujetos a la Ley 29733 (Protección de Datos Personales) y a la Ley 27269 (Firmas y Certificados Digitales), lo que exige procedimientos formales de retorno o eliminación que actualmente no están documentados. S3 Object Lock proporciona protección inversa (evita la eliminación prematura), pero no existe un procedimiento para la eliminación controlada al finalizar el servicio.

**Componentes afectados**: S3, RDS.

**Escenarios de riesgo relacionados**: R-06, R-09, R-10, R-11, R-12.

---

### CLD.9.5.1 — Segregation in Virtual Computing Environments

**Objetivo**: Garantizar que los entornos virtuales de computación estén adecuadamente aislados entre sí, previniendo el acceso no autorizado entre entornos y asegurando que las fallas en un entorno no afecten a otros.

**Responsabilidades**:
- **CSP (AWS)**: Implementar y mantener el aislamiento a nivel de hipervisor entre instancias de diferentes clientes. Garantizar la segregación de red a nivel de infraestructura física.
- **CSC (Tribunal)**: Diseñar e implementar la segregación lógica dentro de su propia infraestructura virtual utilizando VPCs, subredes, Security Groups y Network ACLs. Documentar la arquitectura de segregación y las políticas de acceso entre segmentos.

**Relevancia para la arquitectura del tribunal**: La arquitectura implementa segregación parcial mediante una VPC con subredes públicas y privadas, y Security Groups que controlan el tráfico entre componentes. Sin embargo, no existe documentación formal de la política de segregación ni análisis de si el nivel de aislamiento es suficiente para los requisitos de seguridad del tribunal (datos jurisdiccionales sensibles en la misma VPC que el portal web público).

**Componentes afectados**: VPC, Subredes, Security Groups.

**Escenarios de riesgo relacionados**: R-18, R-19, R-20.

---

### CLD.9.5.2 — Virtual Machine Hardening

**Objetivo**: Definir y aplicar baselines de configuración segura (hardening) para las máquinas virtuales desplegadas en entornos de nube, reduciendo la superficie de ataque mediante la eliminación de servicios innecesarios, la aplicación de configuraciones seguras y el uso de imágenes base endurecidas.

**Responsabilidades**:
- **CSP (AWS)**: Proporcionar AMIs (Amazon Machine Images) base con configuraciones de seguridad documentadas. Ofrecer herramientas como AWS Systems Manager e Inspector para evaluar el cumplimiento de baselines.
- **CSC (Tribunal)**: Definir baselines de endurecimiento basados en estándares reconocidos (CIS Benchmarks, DISA STIGs). Crear y mantener golden images (AMIs personalizadas endurecidas). Verificar periódicamente el cumplimiento de las baselines en las instancias desplegadas.

**Relevancia para la arquitectura del tribunal**: Las instancias EC2 del tribunal ejecutan la aplicación del portal web ciudadano y procesan datos jurisdiccionales sensibles. Actualmente no se documentan baselines de endurecimiento (CIS Benchmarks) ni se utilizan golden images. Las instancias se despliegan desde AMIs estándar de Amazon Linux con configuración mediante user-data, lo que no garantiza un estado de seguridad consistente y verificable.

**Componentes afectados**: EC2.

**Escenarios de riesgo relacionados**: R-03, R-04.

---

### CLD.12.1.5 — Administrator's Operational Security

**Objetivo**: Asegurar que las operaciones administrativas privilegiadas en entornos de nube se realicen de forma segura, con controles adecuados de autenticación, autorización, auditoría y protección de credenciales.

**Responsabilidades**:
- **CSP (AWS)**: Proporcionar mecanismos de autenticación multifactor (MFA), gestión de credenciales (IAM, Secrets Manager), y registro de auditoría de operaciones administrativas (CloudTrail).
- **CSC (Tribunal)**: Implementar MFA para cuentas administrativas, utilizar gestión centralizada de secretos en lugar de credenciales en texto plano, aplicar el principio de mínimo privilegio en roles IAM, y auditar regularmente las operaciones administrativas.

**Relevancia para la arquitectura del tribunal**: AWS Secrets Manager reemplaza la contraseña de base de datos en texto plano que existía en la configuración original de EC2, implementando cifrado con KMS, rotación automática y auditoría de acceso. Este servicio alinea directamente la arquitectura con CLD.12.1.5 al proteger las credenciales administrativas de acceso a RDS.

**Componentes afectados**: Credenciales, Secrets Manager.

**Escenarios de riesgo relacionados**: R-23, R-24.

---

### CLD.12.4.5 — Monitoring of Cloud Services

**Objetivo**: Establecer mecanismos de monitoreo de servicios en la nube que permitan tanto al CSP como al CSC detectar, registrar y responder a eventos de seguridad, garantizando visibilidad sobre el estado de seguridad de los servicios utilizados.

**Responsabilidades**:
- **CSP (AWS)**: Proporcionar servicios de monitoreo y detección de amenazas (CloudWatch, CloudTrail, GuardDuty, Security Hub). Generar logs de infraestructura y hallazgos de seguridad. Garantizar la disponibilidad y la integridad de los logs generados.
- **CSC (Tribunal)**: Ingerir, analizar y actuar sobre los logs y hallazgos proporcionados por el CSP. Configurar alertas y notificaciones para eventos de seguridad relevantes. Implementar pipelines de respuesta automatizada. Retener logs según los requisitos legales y de auditoría.

**Relevancia para la arquitectura del tribunal**: El pipeline GuardDuty → Security Hub → Amazon EventBridge → Amazon SNS implementa el lado CSC del monitoreo de servicios en la nube. AWS como CSP genera los hallazgos de seguridad (GuardDuty) y los centraliza (Security Hub), mientras que el tribunal como CSC los enruta (EventBridge) y notifica (SNS) para su análisis y respuesta. Este pipeline representa una implementación parcial de CLD.12.4.5, ya que cubre la detección y notificación pero no incluye análisis automatizado ni correlación de eventos.

**Componentes afectados**: CloudWatch, CloudTrail, GuardDuty, Security Hub.

**Escenarios de riesgo relacionados**: R-19, R-21, R-22.

---

### CLD.13.1.4 — Alignment of Security Management for Virtual and Physical Networks

**Objetivo**: Garantizar que las políticas de seguridad aplicadas a las redes virtuales en la nube sean consistentes con las políticas de seguridad de las redes físicas de la organización, evitando brechas de seguridad en los puntos de interconexión.

**Responsabilidades**:
- **CSP (AWS)**: Proporcionar mecanismos de conectividad segura entre redes virtuales y físicas (VPN, Direct Connect). Documentar las capacidades y limitaciones de seguridad de la red virtual.
- **CSC (Tribunal)**: Documentar una política de seguridad de red que cubra tanto la red física del tribunal como la VPC en AWS. Asegurar que las reglas de Security Groups y Network ACLs sean consistentes con las políticas de seguridad de la red física. Analizar y documentar la seguridad de la VPN sitio a sitio que conecta ambas redes.

**Relevancia para la arquitectura del tribunal**: La arquitectura incluye una VPN sitio a sitio que conecta la red física del tribunal con la VPC en AWS. Sin embargo, no existe una política documentada que alinee las reglas de seguridad de la VPC (Security Groups, Network ACLs, tablas de enrutamiento) con las políticas de seguridad de la red física del tribunal. Este gap significa que no hay garantía formal de que los controles de seguridad sean consistentes en ambos entornos.

**Componentes afectados**: VPC, VPN, Security Groups.

**Escenarios de riesgo relacionados**: R-18, R-19, R-20.

---

## Tabla 2: Mapeo CLD_Control → Componentes de Arquitectura → Escenarios de Riesgo

| CLD_Control | Nombre | Componentes de arquitectura | Escenarios de riesgo |
|---|---|---|---|
| CLD.6.3.1 | Shared Roles and Responsibilities | EC2, RDS, S3, Lambda, KMS, VPC | Transversal |
| CLD.8.1.5 | Removal of Cloud Service Customer Assets | S3, RDS | R-06, R-09, R-10, R-11, R-12 |
| CLD.9.5.1 | Segregation in Virtual Computing Environments | VPC, Subredes, Security Groups | R-18, R-19, R-20 |
| CLD.9.5.2 | Virtual Machine Hardening | EC2 | R-03, R-04 |
| CLD.12.1.5 | Administrator's Operational Security | Credenciales, Secrets Manager | R-23, R-24 |
| CLD.12.4.5 | Monitoring of Cloud Services | CloudWatch, CloudTrail, GuardDuty, Security Hub | R-19, R-21, R-22 |
| CLD.13.1.4 | Alignment of Security Management for Virtual and Physical Networks | VPC, VPN, Security Groups | R-18, R-19, R-20 |

---

## Guía de Uso

1. Durante la **Etapa 2 — Identificación de Riesgos**, consulte el **Detalle de Controles CLD** para enriquecer el análisis de vulnerabilidades y controles existentes de cada activo con la perspectiva normativa de ISO 27017.
2. Durante la **Etapa 3 — Tratamiento de Riesgos**, consulte la **Tabla 2** para identificar los controles CLD que cada servicio AWS implementado cubre, y complete la tabla de mapeo servicio → CLD_Control → riesgo tratado en su ejercicio.
3. Revise el **Detalle de Controles CLD** para identificar los gaps de cobertura (controles sin implementación actual) que deben considerarse en futuras iteraciones del plan de tratamiento.

> **Nota**: ISO/IEC 27017:2015 complementa el mapeo contra la Cloud Controls Matrix (CCM) v4 de la CSA. Mientras la CCM organiza 197 controles en 17 dominios con enfoque en gobernanza y operaciones de nube, ISO 27017 extiende ISO 27002 con orientación específica para la relación CSP/CSC. Ambos marcos se utilizan conjuntamente para asegurar una cobertura integral de los riesgos identificados en la arquitectura del tribunal. Consulte el material [`referencia-ccm.md`](referencia-ccm.md) para el mapeo CCM v4.

---

*Fuente: ISO/IEC 27017:2015 — Code of practice for information security controls based on ISO/IEC 27002 for cloud services. Controles CLD contextualizados para la arquitectura del Tribunal de Control Constitucional desplegada en AWS.*
