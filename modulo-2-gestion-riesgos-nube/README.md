# 🛡️ Gestión de Riesgos en la Nube

## Índice

- [Descripción General](#descripción-general)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Estructura del Laboratorio](#estructura-del-laboratorio)
- [Flujo del Laboratorio e ISO 27005:2022](#flujo-del-laboratorio-e-iso-270052022)
- [Archivos de Soporte](#archivos-de-soporte)
- [Solución de Problemas](#solución-de-problemas)
- [Limpieza de Recursos](#limpieza-de-recursos)
- [Contenido Adicional](#contenido-adicional)
- [Contribuciones](#contribuciones)
- [Licencia](#licencia)

---

## Descripción General

**Tiempo estimado**: 2 horas (120 minutos)

Este laboratorio práctico guía a los participantes a través de las 5 etapas del proceso de gestión de riesgos definido en ISO/IEC 27005:2022, utilizando servicios reales de AWS. Los participantes asumen el rol de la Oficina de TI de un **Tribunal de Control Constitucional**, cuyo Portal de Gestión Documental y Jurisdiccional está desplegado en AWS con vulnerabilidades intencionales.

El laboratorio se ejecuta en un entorno AWS compartido donde múltiples participantes operan simultáneamente en la misma cuenta, con aislamiento lógico mediante convenciones de nomenclatura con sufijo `{nombre-participante}`.

A lo largo de las 7 partes del laboratorio, los participantes desplegarán infraestructura con CloudFormation, identificarán riesgos con servicios de seguridad de AWS, analizarán y evaluarán esos riesgos usando matrices estandarizadas, implementarán controles de tratamiento, configurarán canales de comunicación automática y verificarán el ciclo completo de monitoreo y revisión.

---

## Objetivos de Aprendizaje

Al completar este laboratorio, los participantes serán capaces de:

- Comprender y aplicar las 5 etapas del proceso de gestión de riesgos de ISO/IEC 27005:2022 en un entorno de nube real
- Utilizar servicios de seguridad de AWS (Config, Inspector, Macie, Security Hub, GuardDuty) para identificar vulnerabilidades, datos sensibles y amenazas
- Analizar y evaluar riesgos utilizando matrices de probabilidad, impacto y evaluación con umbrales de aceptación definidos
- Implementar controles de tratamiento de riesgos con servicios de AWS (Secrets Manager, WAF, S3 Object Lock, Backup) y mapearlos contra la Cloud Controls Matrix (CCM) v4
- Configurar pipelines de comunicación automática de riesgos mediante Amazon SNS y Amazon EventBridge
- Verificar el ciclo completo de monitoreo y revisión: detección, consolidación, enrutamiento y notificación

---

## Prerrequisitos

- Cuenta de AWS con acceso a la consola proporcionada por el instructor
- Infraestructura de red preexistente desplegada por el instructor (VPC, subredes, servicios de seguridad)
- Valores de parámetros de red proporcionados por el instructor (VPC ID, IDs de subredes, nombre del bucket de staging)
- Navegador web actualizado (Chrome, Firefox o Edge)
- Conocimientos básicos de la consola de AWS

---

## Estructura del Laboratorio

| N.° | Parte | Descripción | Duración | Carpeta |
|-----|-------|-------------|----------|---------|
| 1 | Establecimiento del Contexto | Revisar la misión institucional, arquitectura tecnológica, criterios de riesgo y desplegar la infraestructura del participante con CloudFormation | 10 min | [parte-1-establecimiento-del-contexto](parte-1-establecimiento-del-contexto/) |
| 2 | Identificación de Riesgos | Identificar vulnerabilidades, datos sensibles y amenazas usando AWS Config, Amazon Inspector y Amazon Macie | 25 min | [parte-2-identificacion-de-riesgos](parte-2-identificacion-de-riesgos/) |
| 3 | Análisis de Riesgos | Analizar probabilidad e impacto de riesgos usando AWS Security Hub y matrices de criterios | 15 min | [parte-3-analisis-de-riesgos](parte-3-analisis-de-riesgos/) |
| 4 | Evaluación de Riesgos | Comparar niveles de riesgo contra umbrales de aceptación y priorizar riesgos para tratamiento | 10 min | [parte-4-evaluacion-de-riesgos](parte-4-evaluacion-de-riesgos/) |
| 5 | Tratamiento de Riesgos | Implementar controles con Secrets Manager, WAF, S3 Object Lock y Backup; mapear contra CCM v4 | 35 min | [parte-5-tratamiento-de-riesgos](parte-5-tratamiento-de-riesgos/) |
| 6 | Comunicación del Riesgo | Configurar notificación automática de hallazgos con Amazon SNS y Amazon EventBridge | 10 min | [parte-6-comunicacion-del-riesgo](parte-6-comunicacion-del-riesgo/) |
| 7 | Monitoreo y Revisión | Revisar hallazgos de Amazon GuardDuty, verificar pipeline completo y realizar limpieza | 15 min | [parte-7-monitoreo-y-revision](parte-7-monitoreo-y-revision/) |

---

## Flujo del Laboratorio e ISO 27005:2022

El laboratorio sigue fielmente las etapas del proceso de gestión de riesgos definido en ISO/IEC 27005:2022. Cada parte del laboratorio corresponde a una etapa específica del estándar:

**Parte 1 — Etapa 1: Establecimiento del Contexto**
Los participantes revisan el contexto organizacional del Tribunal de Control Constitucional: su misión institucional, objetivos de seguridad (OS-01 a OS-05), la arquitectura tecnológica actual desplegada en AWS, los criterios de riesgo (probabilidad, impacto, umbrales de aceptación) y el apetito de riesgo institucional. Además, despliegan la infraestructura de aplicación del portal mediante CloudFormation, creando el entorno sobre el cual se ejecutará el proceso de gestión de riesgos.

**Parte 2 — Etapa 2.1: Identificación de Riesgos**
Utilizando AWS Config, Amazon Inspector y Amazon Macie, los participantes identifican vulnerabilidades de configuración (RDS sin cifrado, puertos abiertos), vulnerabilidades de software (CVEs en EC2 y Lambda) y datos sensibles expuestos (PII en buckets S3). Estos hallazgos técnicos complementan los 24 escenarios de riesgo (R-01 a R-24) documentados en el inventario de riesgos del Tribunal.

**Parte 3 — Etapa 2.2: Análisis de Riesgos**
Los participantes consultan AWS Security Hub para obtener una vista consolidada de los hallazgos de seguridad con puntuaciones de severidad. Utilizando las matrices de probabilidad e impacto, asignan niveles de riesgo a escenarios clave como credenciales en texto plano (R-23), fallo de zona de disponibilidad (R-01), alteración de resoluciones firmadas (R-11) e incidentes no detectados (R-21).

**Parte 4 — Etapa 2.3: Evaluación de Riesgos**
Aplicando la matriz de evaluación de riesgos 4x4, los participantes comparan los niveles de riesgo calculados contra los umbrales de aceptación del Tribunal (Inaceptable, Requiere tratamiento, Aceptable con monitoreo, Aceptable). Identifican la cadena de riesgo R-03→R-23→R-05→R-06 como la prioridad más alta de tratamiento.

**Parte 5 — Etapa 3: Tratamiento de Riesgos**
Los participantes implementan 4 controles reales en AWS: migración de credenciales a AWS Secrets Manager (trata R-03, R-05, R-23, R-24), protección del portal con AWS WAF (trata R-02, R-04, R-08), inmutabilidad de resoluciones con S3 Object Lock (trata R-11, R-12) y respaldo de datos con AWS Backup (trata R-07, R-12). Cada control se mapea contra los dominios de la Cloud Controls Matrix (CCM) v4 de la CSA.

**Parte 6 — Etapa 4: Comunicación y Consulta del Riesgo**
Los participantes configuran un pipeline de comunicación automática: crean un tópico en Amazon SNS para notificaciones por email y una regla en Amazon EventBridge que captura hallazgos de Security Hub con severidad CRITICAL o HIGH y los enruta al tópico SNS. Este pipeline implementa la comunicación automática del riesgo hacia las partes interesadas.

**Parte 7 — Etapa 5: Monitoreo y Revisión del Riesgo**
Los participantes revisan hallazgos de amenazas en Amazon GuardDuty y verifican que el pipeline completo funciona de extremo a extremo: GuardDuty detecta amenazas → Security Hub consolida hallazgos → EventBridge enruta los de alta severidad → SNS notifica por email. Se cierra el ciclo explicando cómo un hallazgo puede disparar una revisión extraordinaria que vuelva a la Etapa 2, estableciendo el monitoreo continuo.

---

## Archivos de Soporte

El laboratorio utiliza los siguientes archivos de soporte ubicados en la carpeta `infraestructura/`:

| Archivo | Descripción |
|---------|-------------|
| [`infra-instructor.yaml`](infraestructura/infra-instructor.yaml) | Plantilla CloudFormation del instructor: infraestructura de red compartida (VPC, subredes, NAT Gateway) y servicios de seguridad singleton (Config, Inspector, Macie, Security Hub, GuardDuty) |
| [`infra-tribunal.yaml`](infraestructura/infra-tribunal.yaml) | Plantilla CloudFormation del participante: infraestructura de aplicación del Portal de Gestión Documental y Jurisdiccional (ALB, EC2, RDS, S3, Lambda, KMS, CloudTrail) |
| [`user-data.sh`](infraestructura/user-data.sh) | Script de instalación de la aplicación web del portal ciudadano en las instancias EC2 (Apache, PHP, conexión a RDS, acceso a S3) |
| [`lambda-firma-digital/index.py`](infraestructura/lambda-firma-digital/index.py) | Código de la función Lambda que simula la firma digital de resoluciones usando KMS |
| [`lambda-custom-resources/index.py`](infraestructura/lambda-custom-resources/index.py) | Código de las funciones Lambda de Custom Resources para operaciones no soportadas nativamente por CloudFormation (Inspector, Macie, GuardDuty, copia/limpieza de datos S3) |
| [`datos-ejemplo/recurrentes.csv`](infraestructura/datos-ejemplo/recurrentes.csv) | PII ficticia de recurrentes del Tribunal (nombres, DNI, emails, datos sensibles) para detección por Amazon Macie |
| [`datos-ejemplo/resoluciones/*.pdf`](infraestructura/datos-ejemplo/resoluciones/) | Resoluciones firmadas de ejemplo del Tribunal de Control Constitucional |
| [`datos-ejemplo/sentencias/*.pdf`](infraestructura/datos-ejemplo/sentencias/) | Sentencias históricas digitalizadas del Tribunal |

Adicionalmente, la carpeta `materiales/` contiene elementos de referencia no desplegables utilizados durante las Partes 3, 4 y 5:

| Archivo | Descripción |
|---------|-------------|
| [`matriz-probabilidad.md`](materiales/matriz-probabilidad.md) | 4 niveles de probabilidad con descripciones y consideraciones |
| [`matriz-impacto.md`](materiales/matriz-impacto.md) | 4 niveles de impacto con descripciones y ejemplos contextualizados |
| [`matriz-evaluacion-riesgos.md`](materiales/matriz-evaluacion-riesgos.md) | Matriz 4x4 de probabilidad × impacto con umbrales de aceptación |
| [`referencia-ccm.md`](materiales/referencia-ccm.md) | Dominios CCM v4 relevantes con mapeo servicio AWS → dominio CCM → riesgo |
| [`referencia-iso27017.md`](materiales/referencia-iso27017.md) | Controles CLD de ISO/IEC 27017:2015 con mapeo componente AWS → control CLD → riesgo |

---

## Solución de Problemas

Si encuentra dificultades durante este laboratorio, consulte la [Guía de Solución de Problemas](TROUBLESHOOTING.md) que contiene soluciones a errores comunes organizados por parte del laboratorio.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM
- Errores de límites de cuota de AWS

---

## Limpieza de Recursos

Al finalizar el laboratorio, siga las instrucciones de la [Guía de Limpieza](limpieza/README.md) para revertir los cambios manuales realizados durante el laboratorio y eliminar la pila de CloudFormation del participante.

⚠️ **IMPORTANTE**: Elimine ÚNICAMENTE los recursos que contengan su sufijo `{nombre-participante}`. La infraestructura de red y los servicios de seguridad compartidos (desplegados por el instructor) NO deben ser eliminados por los participantes.

---

## Contenido Adicional

Para profundizar en los temas cubiertos en este laboratorio, consulte los siguientes recursos oficiales de AWS:

- [AWS Well-Architected Framework — Security Pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)
- [AWS Security Hub User Guide](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html)
- [Amazon GuardDuty User Guide](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)
- [Amazon Inspector User Guide](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)
- [Amazon Macie User Guide](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)
- [AWS Config User Guide](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)
- [AWS Secrets Manager User Guide](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html)
- [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html)
- [Amazon S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)
- [AWS Backup Developer Guide](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html)
- [Amazon SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/welcome.html)
- [Amazon EventBridge User Guide](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html)
- [AWS Skill Builder — Security Learning Plan](https://explore.skillbuilder.aws/learn/public/learning_plan/view/91/security-learning-plan)
- [ISO/IEC 27005:2022 — Information security risk management](https://www.iso.org/standard/80585.html)
- [CSA Cloud Controls Matrix (CCM) v4](https://cloudsecurityalliance.org/research/cloud-controls-matrix)
- [ISO/IEC 27017:2015 — Code of practice for information security controls for cloud services](https://www.iso.org/standard/43757.html)
- [ISO/IEC 27018:2019 — Code of practice for protection of PII in public clouds](https://www.iso.org/standard/76559.html)

---

## Contribuciones

Las contribuciones a este laboratorio son bienvenidas. Si encuentra errores, tiene sugerencias de mejora o desea agregar contenido adicional, por favor abra un issue o envíe un pull request en el repositorio del proyecto.

---

## Licencia

Este proyecto está licenciado bajo la Licencia MIT. Copyright © 2026 AMBER CLOUD GLOBAL LLC
