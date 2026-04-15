# Etapa 3: Tratamiento de Riesgos

## Proceso de Gestión de Riesgos según ISO/IEC 27005:2022

### Solución: Portal de Gestión Documental y Jurisdiccional — Tribunal de Control Constitucional

---

## Índice

- [Opciones de Tratamiento](#opciones-de-tratamiento)
- [Servicios de AWS como Controles de Tratamiento](#servicios-de-aws-como-controles-de-tratamiento)
- [Plan de Implementación de Controles](#plan-de-implementación-de-controles)
- [Mapeo con la Cloud Controls Matrix (CCM) v4](#mapeo-con-la-cloud-controls-matrix-ccm-v4)
- [Mapeo con ISO/IEC 27017:2015](#mapeo-con-isoiec-270172015)

---

## Opciones de Tratamiento

Según ISO/IEC 27005:2022, las opciones de tratamiento de riesgos son:

| Opción | Descripción | Aplicación en esta solución |
|---|---|---|
| **Mitigar (reducir)** | Implementar controles que reduzcan la probabilidad o el impacto del riesgo | Opción principal para los riesgos Inaceptables y que Requieren tratamiento. Se implementan servicios de AWS como controles técnicos. |
| **Transferir** | Compartir el riesgo con un tercero (seguro, proveedor) | Parcialmente aplicable: AWS asume responsabilidad de la infraestructura física y servicios gestionados según el modelo de responsabilidad compartida. |
| **Evitar** | Eliminar la actividad que genera el riesgo | No aplicable: el portal web y los servicios jurisdiccionales son obligaciones institucionales. |
| **Aceptar** | Aceptar el riesgo residual después del tratamiento | Aplicable a riesgos de nivel Bajo y Medio con controles de monitoreo. |

Para los riesgos priorizados en la Etapa 2.3, se selecciona la opción de **mitigación** mediante la implementación de servicios de AWS como controles técnicos.

---

## Servicios de AWS como Controles de Tratamiento

A partir de los escenarios de riesgo priorizados, se identifican los siguientes servicios de AWS como controles de tratamiento:

| Servicio | Riesgos que trata | Mecanismo de reducción |
|---|---|---|
| **AWS Secrets Manager** | R-03, R-05, R-23, R-24 | Reemplaza la contraseña en texto plano en EC2 por un secreto gestionado, cifrado con KMS, con rotación automática y auditoría de acceso. Rompe la cadena de riesgo más crítica (R-03→R-23→R-05→R-06). |
| **AWS WAF** | R-02, R-04, R-08 | Filtra tráfico malicioso antes de que llegue a las instancias EC2: detección de inyección SQL, cross-site scripting, y reglas gestionadas contra amenazas conocidas. |
| **S3 Object Lock** | R-11, R-12 | Protección WORM para resoluciones firmadas (modo Compliance: inmutabilidad absoluta). Garantiza que una resolución firmada no pueda ser alterada ni eliminada, alineándose con el apetito de riesgo nulo en integridad. |
| **AWS Backup** | R-07, R-12 | Backups automatizados de RDS con políticas de retención, para recuperación ante pérdida de datos. |
| **Amazon EventBridge** | R-21 | Automatiza la respuesta a incidentes enrutando eventos de seguridad de GuardDuty y Security Hub hacia tópicos SNS para notificación. |
| **Amazon SNS** | R-21 | Canal de notificación por email al propietario de riesgo cuando se detectan hallazgos de alta severidad. |

### Servicios complementarios (fuera del alcance del laboratorio)

| Servicio | Riesgos que trata | Mecanismo |
|---|---|---|
| AWS Shield | R-02 | Protección contra DDoS volumétricos (Shield Standard incluido sin costo). |
| AWS Systems Manager Patch Manager | R-03, R-04 | Automatización de parcheo de seguridad en EC2. |
| VPC Flow Logs | R-19 | Registro de tráfico IP en la VPC para detección de anomalías. |

---

## Plan de Implementación de Controles

### Control 1: AWS Secrets Manager (Prioridad 1)

**Riesgos tratados**: R-03, R-05, R-23, R-24

**Objetivo**: Eliminar la credencial en texto plano de las instancias EC2 y reemplazarla por un secreto gestionado con rotación automática.

**Acciones**:
1. Crear un secreto en AWS Secrets Manager con la contraseña maestra de RDS.
2. Configurar rotación automática del secreto.
3. Verificar que la credencial ya no está accesible en texto plano en las instancias EC2.

**Efecto sobre el riesgo**:
- Reduce la probabilidad de R-03 y R-23 de "Muy probable" a "Posible" (la credencial ya no está expuesta en EC2).
- Reduce la probabilidad de R-05 de "Muy probable" a "Posible" (el acceso a RDS requiere acceso al secreto gestionado).
- Elimina R-24 (la rotación automática invalida credenciales comprometidas).

---

### Control 2: AWS WAF (Prioridad 2)

**Riesgos tratados**: R-02, R-04, R-08

**Objetivo**: Proteger el portal web contra ataques de inyección SQL, cross-site scripting y tráfico malicioso.

**Acciones**:
1. Crear una Web ACL en AWS WAF.
2. Agregar las reglas administradas `AWSManagedRulesSQLiRuleSet` (protección contra inyección SQL) y `AWSManagedRulesCommonRuleSet` (protección contra amenazas web comunes) con acción Block.
3. Asociar la Web ACL al Application Load Balancer del portal.

**Efecto sobre el riesgo**:
- Reduce la probabilidad de R-08 de "Probable" a "Posible" (el tráfico malicioso se filtra antes de llegar a la aplicación).
- Reduce la probabilidad de R-04 de "Probable" a "Posible" (las reglas bloquean vectores de ataque comunes).
- Reduce el impacto de R-02 (WAF filtra tráfico malicioso a nivel de aplicación).

---

### Control 3: S3 Object Lock (Prioridad 3)

**Riesgos tratados**: R-11, R-12

**Objetivo**: Garantizar la inmutabilidad de las resoluciones firmadas digitalmente almacenadas en S3.

**Acciones**:
1. Configurar S3 Object Lock en modo Compliance en el bucket de resoluciones.
2. Establecer un período de retención.
3. Verificar que un objeto protegido no puede ser eliminado ni sobrescrito.

**Efecto sobre el riesgo**:
- Reduce el impacto de R-11 a "Bajo" (las resoluciones firmadas no pueden ser alteradas ni eliminadas durante el período de retención).
- Reduce la probabilidad de R-12 de "Posible" a "Poco probable" (Object Lock previene eliminación accidental o maliciosa).

---

### Control 4: AWS Backup (Prioridad 4)

**Riesgos tratados**: R-07, R-12

**Objetivo**: Asegurar la recuperabilidad de los datos jurisdiccionales ante pérdida de la instancia RDS.

**Acciones**:
1. Crear un plan de backup en AWS Backup para la instancia RDS.
2. Definir una política de retención.
3. Verificar que se genera un punto de recuperación.

**Efecto sobre el riesgo**:
- Reduce el impacto de R-07 de "Alto" a "Medio" (los datos son recuperables desde el backup).
- Complementa el tratamiento de R-12 (backup adicional para sentencias históricas).

---

## Mapeo con la Cloud Controls Matrix (CCM) v4

### Justificación de la incorporación de la CCM

Además de los controles del Anexo A de ISO 27001, se incorpora la Cloud Controls Matrix (CCM) v4 de la Cloud Security Alliance (CSA) como marco complementario. La CCM fue diseñada específicamente para entornos de computación en nube y define 197 controles organizados en 17 dominios. Su incorporación se justifica porque:

- La arquitectura está desplegada íntegramente en AWS, requiriendo controles nativos de nube.
- La CCM distingue explícitamente la responsabilidad entre el proveedor de nube (CSP) y el cliente (CSC), alineándose con el modelo de responsabilidad compartida de AWS.
- La CCM se mapea contra más de 40 regulaciones y estándares globales (ISO 27001, NIST 800-53, COBIT, PCI DSS).

### Dominios CCM relevantes

| Dominio CCM | Código | Relevancia para esta solución | Riesgos relacionados |
|---|---|---|---|
| Application & Interface Security | AIS | Seguridad del portal web, protección de APIs | R-04, R-08 |
| Business Continuity Management | BCR | Resiliencia de la arquitectura, estrategias de backup | R-01, R-07, R-12, R-15 |
| Change Control & Configuration Management | CCC | Gestión de cambios en Security Groups, configuración de RDS, código Lambda | R-13, R-18 |
| Cryptography, Encryption & Key Management | CEK | Protección de claves KMS, cifrado de datos | R-16, R-17 |
| Data Security & Privacy Lifecycle Management | DSP | Protección de PII de recurrentes, clasificación de datos | R-05, R-06, R-09, R-10 |
| Governance, Risk Management & Compliance | GRC | Marco de gobernanza, cumplimiento regulatorio | Transversal |
| Identity & Access Management | IAM | Control de acceso, gestión de roles, protección de credenciales | R-03, R-05, R-14, R-23, R-24 |
| Infrastructure & Virtualization Security | IVS | Seguridad de VPC, subredes, Security Groups | R-01, R-02, R-18, R-19, R-20 |
| Logging & Monitoring | LOG | CloudTrail, CloudWatch, detección de incidentes | R-21, R-22 |
| Security Incident Management | SEF | Respuesta a incidentes, investigación forense | R-06, R-20 |
| Threat & Vulnerability Management | TVM | Gestión de vulnerabilidades en EC2 y Lambda | R-03, R-04, R-13 |

### Mapeo de servicios AWS a dominios CCM

| Servicio AWS | Dominios CCM que cubre | Riesgos que trata |
|---|---|---|
| AWS Secrets Manager | IAM, DSP | R-03, R-05, R-23, R-24 |
| AWS WAF | AIS, IVS | R-02, R-04, R-08 |
| S3 Object Lock | DSP, BCR | R-11, R-12 |
| AWS Backup | BCR | R-07, R-12 |
| Amazon EventBridge | LOG, SEF | R-21 |

### Dominios CCM sin cobertura actual

Los siguientes dominios aplican a la solución pero no tienen controles implementados actualmente, representando gaps a considerar:

- **AIS (Application & Interface Security)**: no se documenta si la aplicación del portal implementa prácticas de desarrollo seguro o pruebas de seguridad (SAST/DAST).
- **CCC (Change Control & Configuration Management)**: no se documenta un proceso formal de gestión de cambios para la infraestructura AWS.
- **CEK (Cryptography, Encryption & Key Management)**: las claves KMS existen pero no se documenta la política de clave ni la separación de roles.
- **SEF (Security Incident Management)**: no se documenta un plan de respuesta a incidentes de seguridad.
- **GRC (Governance, Risk Management & Compliance)**: las políticas de seguridad están "inferidas de la arquitectura", indicando ausencia de políticas formales documentadas.


---

## Mapeo con ISO/IEC 27017:2015

Además del mapeo contra la CCM v4, se incorpora ISO/IEC 27017:2015 como segunda dimensión de mapeo normativo. Este estándar extiende ISO 27001/27002 con orientación específica para seguridad en la nube e introduce 7 controles CLD exclusivos para entornos cloud. El mapeo ISO 27017 complementa la perspectiva de la CCM v4, proporcionando trazabilidad adicional entre los servicios AWS implementados como controles de tratamiento y los controles CLD aplicables.

### Mapeo de servicios AWS a controles CLD

| Servicio AWS | CLD_Control | Riesgo tratado | Alineación |
|---|---|---|---|
| AWS Secrets Manager | CLD.12.1.5 (Administrator's Operational Security) | R-03, R-05, R-23, R-24 | Protección de credenciales administrativas con cifrado, rotación y auditoría |
| Amazon EventBridge + Amazon SNS | CLD.12.4.5 (Monitoring of Cloud Services) | R-21 | Pipeline de monitoreo que implementa el lado CSC del monitoreo de servicios en la nube |
| S3 Object Lock | CLD.8.1.5 (Removal of Cloud Service Customer Assets) | R-11, R-12 | Protección inversa: garantiza que los activos del CSC no puedan ser eliminados durante el período de retención |

### Controles CLD sin cobertura actual (gaps)

Los siguientes controles CLD de ISO/IEC 27017:2015 aplican a la arquitectura del tribunal pero no tienen cobertura actual, representando gaps normativos a considerar:

| CLD_Control | Gap identificado | Recomendación |
|---|---|---|
| CLD.6.3.1 (Shared Roles and Responsibilities) | No existe una matriz RACI formal documentada | Formalizar la matriz RACI CSP/CSC para todos los componentes |
| CLD.8.1.5 (Removal of Cloud Service Customer Assets) | No existe procedimiento de offboarding de nube | Documentar procedimiento de retorno/eliminación de datos al terminar el servicio |
| CLD.9.5.2 (Virtual Machine Hardening) | No hay baselines de endurecimiento para EC2 | Implementar CIS benchmarks o golden images para las instancias EC2 |
| CLD.13.1.4 (Alignment of Security Management for Virtual and Physical Networks) | No hay política documentada de alineación de seguridad de red | Documentar política que alinee la seguridad de la VPN con la VPC |
