# Etapa 1: Establecimiento del Contexto

## Proceso de Gestión de Riesgos según ISO/IEC 27005:2022

### Solución: Portal de Gestión Documental y Jurisdiccional — Tribunal de Control Constitucional

---

## Índice

- [1.0 Misión Institucional y Objetivos de Seguridad](#10-misión-institucional-y-objetivos-de-seguridad)
- [1.1 Contexto Externo](#11-contexto-externo)
- [1.2 Contexto Interno](#12-contexto-interno)
- [1.3 Criterios de Riesgo](#13-criterios-de-riesgo)
- [1.4 Alcance](#14-alcance)

---

## 1.0 Misión Institucional y Objetivos de Seguridad

### Misión institucional

El Tribunal de Control Constitucional es el órgano supremo de interpretación y control de la constitucionalidad. Su misión es garantizar la supremacía de la Constitución, la vigencia efectiva de los derechos fundamentales y la resolución de conflictos de competencia entre órganos del Estado. Para cumplir esta misión, la institución emite resoluciones y sentencias con fuerza vinculante que tienen impacto directo en el ordenamiento jurídico nacional y en los derechos de los ciudadanos.

### Objetivos organizacionales relevantes

1. Administrar justicia constitucional de manera oportuna, transparente y accesible para la ciudadanía.
2. Garantizar la publicidad y accesibilidad de las resoluciones y sentencias a través del portal web ciudadano.
3. Modernizar y digitalizar los procesos jurisdiccionales y documentales, incluyendo la firma digital de resoluciones y la digitalización de sentencias históricas.
4. Preservar la integridad y autenticidad de los documentos jurisdiccionales como garantía del Estado de Derecho.

### Objetivos de seguridad de la información

| ID | Objetivo de seguridad | Alineación organizacional |
|---|---|---|
| OS-01 | Garantizar la integridad de las resoluciones y sentencias firmadas digitalmente, de modo que mantengan su validez jurídica a lo largo del tiempo | Objetivos 2 y 4: publicidad de resoluciones y preservación de integridad documental |
| OS-02 | Proteger la confidencialidad de los datos personales sensibles de los recurrentes (datos de salud, detención, orientación sexual, datos familiares, financieros) | Objetivo 1: administrar justicia respetando los derechos fundamentales de los ciudadanos |
| OS-03 | Asegurar la disponibilidad del portal web ciudadano y los servicios de consulta de resoluciones y estado de causas | Objetivo 2: garantizar la accesibilidad de las resoluciones para la ciudadanía |
| OS-04 | Proteger la infraestructura criptográfica (KMS + Lambda) que sustenta la firma digital de resoluciones | Objetivo 3: modernización digital con garantías de autenticidad |
| OS-05 | Mantener la trazabilidad y auditoría de todas las acciones sobre los recursos y datos del sistema | Objetivo 1: transparencia en la administración de justicia constitucional |

---

## 1.1 Contexto Externo

### Marco regulatorio y legal

- **Ley N° 29733 — Ley de Protección de Datos Personales**: la institución almacena y procesa datos personales sensibles de recurrentes (datos de salud, detención, financieros, familiares, orientación sexual). Esta ley obliga a implementar medidas de seguridad técnicas, organizativas y legales para proteger los bancos de datos personales.
- **Ley N° 27269 — Ley de Firmas y Certificados Digitales**: todas las resoluciones del tribunal llevan firma digital con validez jurídica equivalente a la firma manuscrita. La infraestructura criptográfica (Lambda + KMS) debe cumplir con los requisitos técnicos de esta ley.
- **Constitución Política, Artículo 2, incisos 5 y 6**: reconoce el derecho de toda persona a que los servicios informáticos no suministren información que afecte la intimidad personal y familiar.
- **Constitución Política, Artículos 200-204**: define las competencias jurisdiccionales de la institución y su carácter autónomo e independiente.
- **Modelo de responsabilidad compartida de AWS**: AWS es responsable de la seguridad "de" la nube (infraestructura física, hipervisor, red global). La institución es responsable de la seguridad "en" la nube (configuración de servicios, datos, accesos IAM, cifrado, configuración de red, parches de SO en EC2, Security Groups).
- **ISO/IEC 27017:2015 — Código de práctica para controles de seguridad en servicios de nube**: este estándar internacional extiende ISO/IEC 27002 con orientación específica para la seguridad de la información en entornos de computación en la nube. Complementa ISO/IEC 27001 al proporcionar guía de implementación cloud-specific para controles existentes e introduce 7 controles nuevos exclusivos para la nube (controles CLD) que abordan áreas como la segregación de entornos virtuales, el endurecimiento de máquinas virtuales, el monitoreo de servicios en la nube y la división formal de responsabilidades entre el proveedor (CSP) y el cliente (CSC). Su incorporación como marco normativo complementario se justifica porque la arquitectura del tribunal está desplegada íntegramente en AWS, y los controles CLD cubren riesgos específicos de la nube que los marcos regulatorios nacionales no abordan con la misma especificidad. Consulte el material de referencia [`referencia-iso27017.md`](../materiales/referencia-iso27017.md) para el detalle de los 7 controles CLD y su mapeo con los componentes de la arquitectura del tribunal.

### Partes interesadas externas

- **Ciudadanos recurrentes**: personas que presentan demandas constitucionales y cuyos datos personales sensibles son procesados por el sistema.
- **Ciudadanía en general**: usuarios del portal web que consultan resoluciones, jurisprudencia y estado de causas.
- **Poder Judicial**: intercambio de expedientes entre ambas entidades en procesos constitucionales de la libertad.
- **Autoridad Nacional de Protección de Datos Personales**: supervisa el cumplimiento de la Ley 29733.
- **Opinión pública y medios de comunicación**: las resoluciones del tribunal tienen alto impacto político y social.

### Amenazas del entorno externo

- **Ataques dirigidos por motivación política**: las resoluciones afectan temas de alta sensibilidad política, convirtiendo a la institución en un objetivo atractivo.
- **Ciberdelincuencia orientada a datos personales**: los datos de recurrentes tienen valor en el mercado negro.
- **Amenazas a la integridad de resoluciones**: la alteración de una sentencia firmada digitalmente tendría consecuencias jurídicas graves.
- **Ataques DDoS**: el portal web es de acceso público y no cuenta con protección WAF ni AWS Shield Advanced.
- **Ingeniería social dirigida a funcionarios**: los magistrados y funcionarios son objetivos potenciales de phishing y spear-phishing.

---

## 1.2 Contexto Interno

### Arquitectura tecnológica actual

| Componente | Configuración | Ubicación |
|---|---|---|
| VPC | 1 VPC en us-east-1 | AWS |
| ALB | 1 Application Load Balancer en subredes públicas (2 AZs) | Subredes públicas |
| EC2 | 2 instancias en subredes privadas, AZs distintas | Subredes privadas |
| RDS | 1 instancia MySQL sin Multi-AZ | Subred privada |
| S3 | Buckets para documentos jurisdiccionales | Servicio global |
| Lambda | Función de firma digital | Servicio global |
| KMS | Claves de cifrado y firma | Servicio global |
| Archivo de configuración en EC2 | Contraseña maestra de RDS en texto plano | Instancias EC2 |
| CloudWatch | Monitoreo básico (métricas cada 5 min, sin alarmas) | Servicio global |
| CloudTrail | Auditoría de acciones | Servicio global |
| Internet Gateway | Punto de entrada/salida a internet | VPC |
| VPN | Conexión sitio a sitio con infraestructura on-premise | VPC ↔ On-premise |
| Subredes | 2 públicas (ALB), 3 privadas (2 EC2, 1 RDS) | VPC |
| Security Groups | SG del ALB (puerto 80), SG de EC2 (puertos 80, 22, 3389 desde 0.0.0.0/0), SG de RDS (puerto BD desde SG-EC2) | VPC |

### Capacidades y limitaciones del equipo

- La Oficina de Tecnologías de la Información administra la infraestructura y gestiona el portal web, la base de datos y los servicios de firma digital.
- Las limitaciones de la arquitectura actual (sin HA en RDS, sin alarmas, sin WAF, credenciales en texto plano) sugieren restricciones presupuestarias o de capacidad técnica que deben considerarse al proponer tratamientos.

### Matriz RACI de responsabilidades de seguridad en la nube

La siguiente tabla formaliza la división de responsabilidades de seguridad entre AWS como proveedor de servicios en la nube (CSP) y el Tribunal como cliente de servicios en la nube (CSC) para cada componente principal de la arquitectura. Esta matriz permite identificar con claridad quién es responsable de cada aspecto de seguridad, facilitando la rendición de cuentas y la auditoría.

| Componente | Seguridad física | Parcheo de infraestructura | Configuración de seguridad | Gestión de datos | Monitoreo |
|---|---|---|---|---|---|
| EC2 | AWS (R) | CSC (R) | CSC (R) | CSC (R) | Compartido |
| RDS | AWS (R) | AWS (R) | CSC (R) | CSC (R) | Compartido |
| S3 | AWS (R) | AWS (R) | CSC (R) | CSC (R) | Compartido |
| Lambda | AWS (R) | AWS (R) | CSC (R) | CSC (R) | Compartido |
| KMS | AWS (R) | AWS (R) | CSC (R) | CSC (R) | Compartido |
| VPC/Subredes | AWS (R) | AWS (R) | CSC (R) | N/A | Compartido |

> **Nota**: Esta matriz está alineada con el control CLD.6.3.1 (Shared Roles and Responsibilities) de ISO/IEC 27017:2015, que establece la obligación de documentar y comunicar de forma clara la división de responsabilidades de seguridad entre el CSP y el CSC. En el contexto de AWS, "AWS (R)" indica que AWS es responsable de ese aspecto, "CSC (R)" indica que el Tribunal es responsable, y "Compartido" indica que ambas partes tienen responsabilidades complementarias — AWS proporciona los servicios de monitoreo (CloudWatch, CloudTrail, GuardDuty) y el Tribunal es responsable de configurarlos, ingerir los datos y actuar sobre ellos.

---

## 1.3 Criterios de Riesgo

### Criterios de impacto

| Nivel | Descripción | Ejemplos en esta solución |
|---|---|---|
| Crítico | Compromiso de datos con validez jurídica, exposición masiva de datos sensibles, invalidación de resoluciones firmadas, sanciones legales graves | Compromiso de claves KMS, alteración de sentencias firmadas, exfiltración masiva de PII de recurrentes |
| Alto | Interrupción prolongada del servicio público (>4 horas), exposición parcial de datos personales, pérdida de datos no recuperable inmediatamente | Pérdida de base de datos RDS sin backup reciente, acceso no autorizado a un bucket S3 con resoluciones |
| Medio | Degradación del servicio, pérdida parcial de funcionalidad, impacto operativo interno, incidente contenido | Fallo de Lambda que impide firmar resoluciones temporalmente, saturación de RDS que ralentiza el portal |
| Bajo | Impacto menor, recuperación rápida (<1 hora), sin exposición de datos, sin afectación al servicio público | Error en una consulta específica del portal, fallo transitorio de Lambda con reintento exitoso |

### Criterios de probabilidad

| Nivel | Descripción | Consideraciones |
|---|---|---|
| Muy probable | Esperable en el corto plazo (próximos 12 meses) dadas las condiciones actuales | Sin controles implementados o controles claramente insuficientes (ej: credenciales en texto plano, puertos 22/3389 abiertos a 0.0.0.0/0) |
| Probable | Podría ocurrir en el mediano plazo (1-3 años); existen condiciones que lo facilitan | Algún control pero insuficiente (ej: inyección SQL con RDS en subred privada pero sin WAF) |
| Posible | Poco probable en condiciones normales; existen controles efectivos o la amenaza requiere capacidades avanzadas | Riesgos mitigados por servicios gestionados de AWS o controles robustos |
| Poco probable | Excepcional; requiere convergencia de múltiples factores improbables | Compromiso simultáneo de múltiples capas de seguridad de AWS |

### Criterios de aceptación del riesgo

| Criterio | Umbral |
|---|---|
| **Inaceptable** | Cualquier riesgo que comprometa la integridad de resoluciones firmadas o la confidencialidad de datos sensibles de recurrentes. Cualquier riesgo de nivel Crítico. |
| **Requiere tratamiento** | Riesgos de nivel Alto. Riesgos que afecten la disponibilidad del portal por más de 4 horas. Riesgos que expongan datos personales. |
| **Aceptable con monitoreo** | Riesgos de nivel Medio, siempre que existan controles de detección. Riesgos donde el costo de tratamiento supera significativamente el impacto. |
| **Aceptable** | Riesgos de nivel Bajo con controles existentes efectivos. |

### Apetito de riesgo institucional

El tribunal adopta un apetito de riesgo **conservador** en materia de seguridad de la información, fundamentado en la naturaleza de los datos que maneja y la validez jurídica de sus resoluciones.

| Dimensión de seguridad | Apetito de riesgo | Justificación |
|---|---|---|
| Integridad de resoluciones y sentencias firmadas | Nulo (cero tolerancia) | La alteración de un documento con valor jurídico vinculante es inaceptable bajo cualquier circunstancia |
| Confidencialidad de datos personales sensibles | Nulo (cero tolerancia) | La institución que resuelve hábeas data no puede vulnerar la privacidad de los ciudadanos |
| Confidencialidad de datos personales no sensibles | Muy bajo | Se acepta únicamente riesgo residual mínimo después de implementar controles |
| Disponibilidad del portal ciudadano | Bajo | Se tolera indisponibilidad planificada y ventanas breves (<4 horas) |
| Disponibilidad de servicios internos | Bajo | Se tolera degradación temporal siempre que no afecte plazos jurisdiccionales |
| Trazabilidad y auditoría | Muy bajo | Se requiere registro completo de acciones sobre recursos y datos |

### Método de evaluación de riesgos

Se utiliza el **enfoque basado en activos** (asset-based approach) descrito en ISO/IEC 27005:2022. Este enfoque fue seleccionado porque:

- La institución cuenta con un inventario claro de activos tecnológicos que permite una identificación granular de amenazas y vulnerabilidades por activo.
- La arquitectura en AWS tiene componentes bien definidos (EC2, RDS, S3, Lambda, KMS, VPC) con superficies de ataque específicas.
- Permite mapear directamente cada riesgo a controles específicos, facilitando la trazabilidad riesgo → control → tratamiento.

El proceso sigue esta secuencia para cada activo:

1. Identificar las amenazas aplicables al activo.
2. Identificar las vulnerabilidades que podrían ser explotadas.
3. Evaluar la probabilidad de explotación (usando los criterios de probabilidad).
4. Evaluar el impacto potencial sobre confidencialidad, integridad y disponibilidad (usando los criterios de impacto).
5. Determinar el nivel de riesgo resultante.
6. Comparar contra los criterios de aceptación para decidir el tratamiento.

### Propietario de riesgo

El **Jefe de la Oficina de Tecnologías de la Información** es designado como propietario de riesgo para todos los riesgos de seguridad identificados. Sus responsabilidades incluyen aprobar los resultados de la evaluación, aprobar el plan de tratamiento, aceptar riesgos residuales, y escalar al Pleno del Tribunal los riesgos clasificados como inaceptables que requieran decisiones presupuestarias significativas.

### Periodicidad de revisión

| Tipo de revisión | Frecuencia | Alcance |
|---|---|---|
| Revisión integral del análisis de riesgos | Semestral | Reevaluación completa de todos los riesgos, verificación de efectividad de controles |
| Revisión del contexto y criterios | Anual | Actualización del contexto externo e interno, criterios de impacto, probabilidad y aceptación |
| Revisión por cambio significativo | Ante cada evento disparador | Reevaluación de riesgos afectados por el cambio |
| Revisión post-incidente | Después de cada incidente | Análisis del incidente, reevaluación de riesgos relacionados |

**Eventos disparadores de revisión extraordinaria**: cambios en la arquitectura de AWS, cambios en legislación, incidentes de seguridad, publicación de vulnerabilidades críticas, cambios organizacionales significativos, alertas de inteligencia de amenazas.

---

## 1.4 Alcance

### Activos incluidos

- **Infraestructura**: VPC, Internet Gateway, VPN, subredes, tablas de enrutamiento, Security Groups
- **Balanceo de carga**: ALB en subredes públicas
- **Cómputo**: 2 instancias EC2 en subredes privadas con portal web ciudadano
- **Base de datos**: instancia RDS (datos jurisdiccionales y PII de recurrentes)
- **Almacenamiento**: buckets S3 (resoluciones y sentencias firmadas)
- **Cómputo serverless**: funciones Lambda (firma digital)
- **Criptografía**: claves KMS (firma digital y cifrado)
- **Credencial**: contraseña maestra de RDS en archivo de configuración en EC2
- **Monitoreo**: CloudWatch (métricas básicas)
- **Auditoría**: CloudTrail (registro de acciones)

### Datos incluidos

- Datos personales de recurrentes (PII): identidad, salud, detención, financieros, familiares, orientación sexual
- Documentos jurisdiccionales: proyectos de resolución, resoluciones firmadas, sentencias con valor legal
- Metadatos de expedientes y causas constitucionales
- Credenciales de acceso a la base de datos
- Logs de auditoría y métricas de infraestructura
- Claves criptográficas

### Exclusiones

- Infraestructura on-premise de las sedes del tribunal (solo se considera la conexión VPN como punto de integración)
- Dispositivos de los magistrados y funcionarios
- Procesos jurisdiccionales en sí (deliberación del Pleno, votación)
- Sistemas del Poder Judicial
- Seguridad física de los centros de datos de AWS (responsabilidad de AWS)
