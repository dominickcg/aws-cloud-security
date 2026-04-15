# Etapa 2.1: Identificación de Riesgos

## Proceso de Gestión de Riesgos según ISO/IEC 27005:2022

### Solución: Portal de Gestión Documental y Jurisdiccional — Tribunal de Control Constitucional

---

## Índice

- [Enfoque Aplicado](#enfoque-aplicado)
- [Servicios de AWS como Herramientas de Identificación](#servicios-de-aws-como-herramientas-de-identificación)
- [Inventario de Activos y Análisis por Activo](#inventario-de-activos-y-análisis-por-activo)
- [Resumen de Escenarios de Riesgo (R-01 a R-24)](#resumen-de-escenarios-de-riesgo-r-01-a-r-24)
- [Cadenas de Riesgo Identificadas](#cadenas-de-riesgo-identificadas)

---

## Enfoque Aplicado

Siguiendo lo definido en la Etapa 1 (sección 1.3, Método de evaluación de riesgos), se aplica el **enfoque basado en activos** (asset-based approach) de ISO/IEC 27005:2022. Para cada activo dentro del alcance se identifican:

1. Las **amenazas** aplicables al activo.
2. Las **vulnerabilidades** del activo que podrían ser explotadas por cada amenaza.
3. Los **controles existentes** que reducen la probabilidad o el impacto.
4. Las **consecuencias potenciales** sobre la confidencialidad, integridad y disponibilidad.

El resultado es un inventario de escenarios de riesgo que sirve como insumo para las etapas de análisis (2.2) y evaluación (2.3).

---

## Servicios de AWS como Herramientas de Identificación

La identificación de riesgos se realizó mediante análisis documental de la arquitectura descrita en la Etapa 1. En un entorno productivo, los siguientes servicios de AWS proporcionan insumos directos a este proceso:

| Servicio | Rol en la identificación |
|---|---|
| **Amazon Inspector** | Escaneo continuo de instancias EC2 y funciones Lambda para identificar vulnerabilidades de software (CVEs) y exposición de red. Genera hallazgos con puntuación de severidad ajustada al entorno. |
| **AWS Config** | Descubrimiento y rastreo de la configuración de todos los recursos AWS, evaluando continuamente contra reglas de conformidad. Identifica vulnerabilidades de configuración como Security Groups con puertos abiertos, buckets S3 sin cifrado o con acceso público, RDS sin cifrado en reposo. |
| **IAM Access Analyzer** | Análisis de políticas IAM para identificar accesos excesivos o no intencionados, detectar acceso público o cross-account a recursos, y generar políticas de mínimo privilegio. |
| **Amazon Macie** | Descubrimiento y clasificación automática de datos sensibles en buckets S3 mediante machine learning y pattern matching. Identifica qué buckets contienen PII y evalúa la postura de seguridad de cada bucket. |

---

## Inventario de Activos y Análisis por Activo

### Activo 1: Instancias EC2 y ALB

**Función**: Alojan el portal web ciudadano que sirve resoluciones, sentencias y estado de causas. El ALB distribuye el tráfico HTTP hacia las instancias EC2 en subredes privadas.

**Amenazas identificadas**:
- Acceso no autorizado mediante explotación de vulnerabilidades del SO o servicios expuestos (puertos 22 y 3389 abiertos a 0.0.0.0/0).
- Denegación de servicio (DDoS) contra el portal web a través del ALB sin protección WAF.
- Acceso no autorizado a la contraseña maestra de RDS almacenada en texto plano en el archivo de configuración.
- Compromiso de las instancias como vector de movimiento lateral hacia RDS, S3, Lambda o KMS.
- Modificación no autorizada del contenido del portal web (defacement).

**Vulnerabilidades identificadas**:
- Security Groups con puertos 22 y 3389 abiertos a 0.0.0.0/0 (vulnerabilidad intencional).
- Sin WAF protegiendo el tráfico entrante al ALB.
- Contraseña maestra de RDS en texto plano en archivo de configuración accesible.
- Sin proceso documentado de parcheo de seguridad.

**Controles existentes**: Security Groups configurados, CloudTrail, CloudWatch con métricas básicas (sin alarmas).

### Perspectiva ISO/IEC 27017:2015

**Control aplicable**: CLD.9.5.2 — Virtual Machine Hardening

El control CLD.9.5.2 de ISO/IEC 27017:2015 establece que el cliente del servicio en la nube (CSC) debe definir y aplicar baselines de configuración segura para las máquinas virtuales que opera en el entorno del proveedor (CSP). Esto incluye la adopción de benchmarks reconocidos (como los CIS Benchmarks) y el uso de imágenes base endurecidas (golden images) como punto de partida para los despliegues.

**Vulnerabilidad adicional identificada desde la perspectiva CLD.9.5.2**:
- No existen CIS Benchmarks aplicados ni golden images definidas para las instancias EC2 del tribunal. Las instancias se despliegan desde AMIs estándar sin un proceso documentado de endurecimiento, lo que amplía la superficie de ataque y facilita la explotación de configuraciones por defecto inseguras.

**Riesgos relacionados**: R-03 (acceso no autorizado a la instancia que expone credenciales), R-04 (defacement del portal web por explotación de vulnerabilidades). La ausencia de baselines de endurecimiento incrementa la probabilidad de materialización de ambos escenarios.

---

### Activo 2: Instancia RDS

**Función**: Almacena datos jurisdiccionales (expedientes, causas constitucionales, metadatos) y datos personales sensibles de recurrentes (identidad, salud, detención, financieros, familiares, orientación sexual).

**Amenazas identificadas**:
- Acceso no autorizado mediante la contraseña maestra expuesta en EC2.
- Inyección SQL desde el portal web si la aplicación no sanitiza entradas.
- Pérdida de datos por fallo de la instancia sin failover automático (sin Multi-AZ).
- Exfiltración masiva de datos personales sensibles.
- Corrupción o alteración de datos jurisdiccionales.

**Vulnerabilidades identificadas**:
- Sin Multi-AZ: no hay failover automático.
- Contraseña maestra expuesta en texto plano, sin rotación automática.
- Sin cifrado en reposo (encryption at rest) documentado.
- Sin WAF que filtre tráfico malicioso antes de llegar a la aplicación.
- Política de backups no documentada.

**Controles existentes**: RDS en subred privada, Security Groups, CloudTrail.

---

### Activo 3: Buckets S3

**Función**: Almacenan documentos jurisdiccionales: resoluciones firmadas digitalmente y sentencias con valor legal, incluyendo sentencias históricas digitalizadas desde 1996.

**Amenazas identificadas**:
- Acceso no autorizado por políticas de acceso mal configuradas.
- Exposición pública accidental de documentos jurisdiccionales.
- Exfiltración de proyectos de resolución antes de su publicación oficial.
- Alteración o eliminación de resoluciones firmadas, comprometiendo su validez jurídica.
- Eliminación de sentencias históricas digitalizadas (pérdida irreversible).

**Vulnerabilidades identificadas**:
- Block Public Access no habilitado en al menos un bucket.
- Sin cifrado en reposo documentado (SSE-S3, SSE-KMS).
- Sin versionado de objetos documentado.
- Sin MFA Delete ni replicación cross-region.

**Controles existentes**: CloudTrail, KMS disponible para cifrado.

---

### Activo 4: Función Lambda (firma digital)

**Función**: Ejecuta el proceso de firma digital de resoluciones, otorgándoles validez jurídica equivalente a la firma manuscrita.

**Amenazas identificadas**:
- Compromiso de la función mediante inyección de código o modificación de configuración.
- Abuso del rol de ejecución para acceder a recursos no autorizados.
- Denegación de servicio (throttling, agotamiento de concurrencia).
- Alteración del código para producir firmas inválidas sin detección inmediata.

**Vulnerabilidades identificadas**:
- Rol IAM de ejecución no documentado respecto a mínimo privilegio.
- Sin versionado de la función ni alias para controlar despliegues.
- Sin monitoreo específico de invocaciones o cambios de configuración.

**Controles existentes**: Lambda es servicio gestionado por AWS, CloudTrail, KMS gestiona las claves (separación de clave y código).

---

### Activo 5: Claves KMS

**Función**: Claves criptográficas gestionadas que sustentan la firma digital de resoluciones y el cifrado de datos. Son el ancla de confianza del sistema de firma digital.

**Amenazas identificadas**:
- Compromiso de las políticas de clave que permita uso no autorizado.
- Eliminación o deshabilitación de claves (accidental o maliciosa).
- Uso no autorizado para firmar documentos fraudulentos.

**Vulnerabilidades identificadas**:
- Política de clave no documentada.
- Sin separación de roles documentada entre administración y uso.
- Sin alarmas sobre eventos de uso o administración de claves.

**Controles existentes**: KMS es servicio gestionado, material criptográfico nunca sale de KMS, CloudTrail registra todas las operaciones.

---

### Activo 6: VPC, Subredes, Security Groups e Internet Gateway

**Función**: Infraestructura de red que define el perímetro, la segmentación y el control de tráfico de toda la solución.

**Amenazas identificadas**:
- Modificación no autorizada de Security Groups que exponga recursos internos.
- Modificación de tablas de enrutamiento que redirija tráfico.
- Reconocimiento y escaneo de puertos desde internet (puertos 22/3389 abiertos).

**Vulnerabilidades identificadas**:
- Security Groups de EC2 con puertos 22 y 3389 abiertos a 0.0.0.0/0.
- Sin WAF protegiendo el ALB.
- Sin Network ACLs restrictivas como segunda capa.
- Sin VPC Flow Logs para registrar tráfico de red.

**Controles existentes**: Separación en subredes públicas y privadas, Security Groups con reglas explícitas, ALB como punto de entrada.

### Perspectiva ISO/IEC 27017:2015

**Control aplicable 1**: CLD.9.5.1 — Segregation in Virtual Computing Environments

El control CLD.9.5.1 de ISO/IEC 27017:2015 requiere que los entornos virtuales de computación mantengan un aislamiento lógico adecuado entre los diferentes componentes y niveles de servicio. En la arquitectura del tribunal, este control se encuentra **parcialmente implementado** mediante la separación en subredes públicas y privadas dentro de la VPC, lo que proporciona segmentación de red entre el ALB (subred pública) y los recursos internos como EC2 y RDS (subredes privadas). Sin embargo, no existe documentación formal que justifique el diseño de segregación ni una evaluación periódica de su efectividad.

**Control aplicable 2**: CLD.13.1.4 — Alignment of Security Management for Virtual and Physical Networks

El control CLD.13.1.4 de ISO/IEC 27017:2015 establece que las políticas de seguridad de las redes virtuales deben ser consistentes y estar alineadas con las políticas de seguridad de las redes físicas del CSC. En la arquitectura del tribunal, se identifica un **gap normativo**: no existe una política documentada que alinee la seguridad de la VPN sitio a sitio (que conecta la red on-premise del tribunal con la VPC en AWS) con las políticas de seguridad de la VPC. Tampoco se ha realizado un análisis formal de la postura de seguridad de la conexión VPN desde la perspectiva de la red virtual.

**Riesgos relacionados**: R-18 (modificación no autorizada de Security Groups que expone recursos internos), R-19 (ausencia de Flow Logs que impide detectar tráfico malicioso), R-20 (movimiento lateral desde red on-premise comprometida hacia recursos en AWS). La falta de documentación formal de las políticas de segregación y alineación de red dificulta la verificación de que los controles existentes son suficientes para mitigar estos riesgos.

---

### Activo 7: VPN sitio a sitio

**Función**: Conexión cifrada entre la infraestructura on-premise del tribunal y la VPC en AWS.

**Amenazas identificadas**:
- Compromiso de credenciales o certificados de la VPN.
- Uso como vector de movimiento lateral desde red on-premise comprometida.
- Interrupción de la conexión que aísle la infraestructura.

**Vulnerabilidades identificadas**:
- Infraestructura on-premise fuera del alcance del análisis (postura de seguridad desconocida).
- Configuración y monitoreo de la VPN no documentados.

**Controles existentes**: VPN proporciona cifrado en tránsito, AWS gestiona el endpoint del lado nube.

---

### Activo 8: CloudWatch y CloudTrail

**Función**: CloudWatch proporciona métricas de infraestructura. CloudTrail proporciona auditoría de acciones sobre recursos AWS.

**Amenazas identificadas**:
- Deshabilitación o modificación de CloudTrail para eliminar rastros de actividad maliciosa.
- Eliminación o alteración de logs almacenados en S3.
- Falta de detección de incidentes por ausencia de alarmas en CloudWatch.

**Vulnerabilidades identificadas**:
- CloudWatch sin alarmas configuradas: no hay detección automática de eventos anómalos.
- Métricas cada 5 minutos (monitoreo básico), granularidad limitada.
- Logs de CloudTrail sin protección contra eliminación (Object Lock, bucket policy).
- Sin validación de integridad de logs habilitada.

**Controles existentes**: CloudTrail habilitado, CloudWatch recopila métricas básicas.

### Perspectiva ISO/IEC 27017:2015

**Control aplicable**: CLD.12.4.5 — Monitoring of Cloud Services

El control CLD.12.4.5 de ISO/IEC 27017:2015 establece una responsabilidad compartida en el monitoreo de servicios en la nube. Por un lado, el CSP (AWS) tiene la obligación de proporcionar capacidades de monitoreo, logs de actividad y métricas de los servicios que opera — lo cual AWS cumple mediante CloudTrail (auditoría de API), CloudWatch (métricas de infraestructura), GuardDuty (detección de amenazas) y Security Hub (postura de seguridad). Por otro lado, el CSC (Tribunal) tiene la responsabilidad de ingerir, analizar y actuar sobre esos logs y métricas para detectar incidentes de seguridad en su entorno.

**Gap identificado desde la perspectiva CLD.12.4.5**:
- Si bien AWS proporciona los mecanismos de monitoreo (lado CSP), el tribunal no ha implementado completamente su responsabilidad como CSC: CloudWatch no tiene alarmas configuradas para detección automática de eventos anómalos, y no existe un pipeline de análisis y notificación que transforme los logs y hallazgos en alertas accionables. Esto significa que la capacidad de monitoreo existe a nivel de infraestructura, pero no se traduce en detección efectiva de incidentes.

**Riesgos relacionados**: R-19 (ausencia de Flow Logs que impide detectar tráfico malicioso), R-21 (incidentes no detectados por ausencia de alarmas configuradas). El incumplimiento del lado CSC del control CLD.12.4.5 es un factor directo en la probabilidad de materialización de estos escenarios.

---

### Activo 9: Credenciales de base de datos

**Función**: Contraseña maestra de RDS almacenada en archivo de configuración en las instancias EC2. Otorga acceso administrativo completo a la base de datos.

**Amenazas identificadas**:
- Lectura del archivo por cualquier usuario o proceso con acceso a la instancia.
- Exfiltración por un atacante con ejecución remota de código en EC2.
- Uso de la contraseña para acceder directamente a RDS desde cualquier punto con conectividad.
- Ausencia de rotación que permite uso indefinido de credencial comprometida.

**Vulnerabilidades identificadas**:
- Contraseña en texto plano, sin cifrado.
- Sin rotación automática.
- Sin auditoría de acceso al archivo.
- Sin uso de Secrets Manager ni SSM Parameter Store.

**Controles existentes**: Ninguno específico para la protección de esta credencial.

---

## Resumen de Escenarios de Riesgo (R-01 a R-24)

| ID | Activo | Escenario de riesgo | Dimensión afectada |
|---|---|---|---|
| R-01 | EC2/ALB | Fallo de una AZ que degrada el servicio del portal (RDS sin Multi-AZ como punto único de fallo) | Disponibilidad |
| R-02 | EC2/ALB | Ataque DDoS contra el portal web a través del ALB sin protección WAF | Disponibilidad |
| R-03 | EC2 | Acceso no autorizado a la instancia que expone la contraseña de RDS en texto plano | Confidencialidad |
| R-04 | EC2 | Defacement del portal web por explotación de vulnerabilidades | Integridad |
| R-05 | RDS | Acceso no autorizado a la base de datos mediante la contraseña expuesta en EC2 | Confidencialidad |
| R-06 | RDS | Exfiltración masiva de datos personales sensibles de recurrentes | Confidencialidad |
| R-07 | RDS | Pérdida de datos por fallo de la instancia RDS sin Multi-AZ ni backup verificado | Disponibilidad, Integridad |
| R-08 | RDS | Inyección SQL desde el portal web que compromete datos jurisdiccionales | Confidencialidad, Integridad |
| R-09 | S3 | Exposición pública accidental de documentos jurisdiccionales por mala configuración | Confidencialidad |
| R-10 | S3 | Exfiltración de proyectos de resolución antes de su publicación oficial | Confidencialidad |
| R-11 | S3 | Eliminación o alteración de resoluciones firmadas que invalida su valor jurídico | Integridad |
| R-12 | S3 | Pérdida de sentencias históricas digitalizadas sin posibilidad de recuperación | Disponibilidad, Integridad |
| R-13 | Lambda | Compromiso de la función de firma digital que permite firmar documentos no autorizados | Integridad |
| R-14 | Lambda | Abuso del rol IAM de Lambda para acceder a recursos no autorizados | Confidencialidad |
| R-15 | Lambda | Indisponibilidad de la función de firma que bloquea el ciclo jurisdiccional | Disponibilidad |
| R-16 | KMS | Uso no autorizado de claves para firmar documentos fraudulentos | Integridad |
| R-17 | KMS | Eliminación o deshabilitación de claves que invalida firmas existentes y futuras | Disponibilidad, Integridad |
| R-18 | VPC/Red | Modificación no autorizada de Security Groups que expone recursos internos | Confidencialidad |
| R-19 | VPC/Red | Ausencia de Flow Logs que impide detectar tráfico malicioso | Trazabilidad |
| R-20 | VPN | Movimiento lateral desde red on-premise comprometida hacia recursos en AWS | Confidencialidad |
| R-21 | CloudWatch | Incidentes no detectados por ausencia de alarmas configuradas | Detección |
| R-22 | CloudTrail | Eliminación o alteración de logs de auditoría por un atacante | Trazabilidad |
| R-23 | Credenciales | Contraseña maestra de RDS en texto plano accesible por cualquier usuario/proceso en EC2 | Confidencialidad |
| R-24 | Credenciales | Ausencia de rotación que permite uso indefinido de credencial comprometida | Confidencialidad |

---

## Cadenas de Riesgo Identificadas

Los escenarios R-03, R-05, R-06 y R-23 forman una **cadena de riesgo interconectada**:

```
R-03 (Compromiso de EC2) → R-23 (Exposición de credencial) → R-05 (Acceso a RDS) → R-06 (Exfiltración de PII)
```

El compromiso de una instancia EC2 (R-03) expone la credencial en texto plano (R-23), que habilita el acceso no autorizado a RDS (R-05), que permite la exfiltración masiva de datos personales sensibles de recurrentes (R-06). Esta cadena representa el **vector de ataque más crítico** de toda la arquitectura y será la prioridad más alta de tratamiento en la Etapa 3.
