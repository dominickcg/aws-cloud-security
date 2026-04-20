# 📝 Módulo 3: Auditoría de Cumplimiento Normativo en AWS

## Índice

- [Descripción General](#descripción-general)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Estructura del Laboratorio](#estructura-del-laboratorio)
- [Flujo del Laboratorio](#flujo-del-laboratorio)
- [Archivos de Soporte](#archivos-de-soporte)
- [Solución de Problemas](#solución-de-problemas)
- [Limpieza de Recursos](#limpieza-de-recursos)
- [Contenido Adicional](#contenido-adicional)
- [Contribuciones](#contribuciones)
- [Licencia](#licencia)

---

## Descripción General

**Tiempo estimado**: 1 hora 30 minutos (90 minutos)

Este laboratorio práctico guía a los participantes a través de un ciclo completo de auditoría de cumplimiento normativo en AWS. Los participantes asumen el rol del equipo de seguridad de una **entidad pública peruana** que debe demostrar el cumplimiento normativo de su infraestructura en la nube ante la Autoridad Nacional de Protección de Datos Personales (ANPD) y auditorías externas.

El laboratorio se ejecuta en un entorno AWS compartido donde múltiples participantes operan simultáneamente en la misma cuenta, con aislamiento lógico mediante convenciones de nomenclatura con sufijo `{nombre-participante}`.

El principio rector del laboratorio es: **cada parte comienza con el requerimiento regulatorio peruano específico que se está verificando, y la actividad en AWS es la herramienta para demostrar dicho cumplimiento**. La narrativa es "demostrar cumplimiento de la normativa peruana usando AWS", NO "usar herramientas de AWS".

---

## Objetivos de Aprendizaje

Al completar este laboratorio, los participantes serán capaces de:

- Establecer un marco de auditoría de cumplimiento normativo usando servicios de AWS
- Ejecutar evaluaciones automatizadas de cumplimiento con AWS Config, Security Hub y Audit Manager
- Remediar no conformidades y generar evidencia de auditoría
- Demostrar trazabilidad de acciones y completar un informe de auditoría

---

## Prerrequisitos

- Cuenta de AWS con las credenciales proporcionadas por el instructor
- AWS Config Recorder habilitado en la cuenta/región (configurado por el instructor)
- Navegador web moderno

---

## Estructura del Laboratorio

| Parte | Título | Descripción | Tiempo | Carpeta |
|-------|--------|-------------|--------|---------|
| 1 | Marco de Auditoría | Desplegar infraestructura, verificar certificaciones en AWS Artifact, configurar reglas de AWS Config y verificar CloudTrail | 25 min | [parte-1-marco-de-auditoria](parte-1-marco-de-auditoria/) |
| 2 | Evaluación de Cumplimiento | Habilitar AWS Security Hub, crear evaluación en AWS Audit Manager y clasificar hallazgos | 20 min | [parte-2-evaluacion-de-cumplimiento](parte-2-evaluacion-de-cumplimiento/) |
| 3 | Remediación y Evidencia | Remediar cifrado y acceso público en S3, verificar conformidad en AWS Config y generar evidencia | 25 min | [parte-3-remediacion-y-evidencia](parte-3-remediacion-y-evidencia/) |
| 4 | Trazabilidad y Auditoría | Consultar trazabilidad en CloudTrail y completar informe de auditoría | 20 min | [parte-4-trazabilidad-y-auditoria](parte-4-trazabilidad-y-auditoria/) |

---

## Flujo del Laboratorio

El laboratorio sigue el ciclo completo de auditoría de cumplimiento normativo: Marco → Evaluación → Remediación → Trazabilidad. Cada parte se conecta con la siguiente para formar un proceso integral de auditoría.

**Parte 1 — Marco de Auditoría (25 min)**
Los participantes establecen las bases de la auditoría: despliegan infraestructura intencionalmente no conforme con CloudFormation, verifican las certificaciones ISO del proveedor de nube en AWS Artifact (según los Lineamientos SeGDi), configuran reglas de AWS Config mapeadas a controles normativos peruanos específicos y verifican que CloudTrail está registrando acciones para cumplir con el Art. 5.6 de la Ley 29733.

**Parte 2 — Evaluación de Cumplimiento (20 min)**
Con el marco establecido, los participantes ejecutan evaluaciones automatizadas: habilitan AWS Security Hub con el estándar "AWS Foundational Security Best Practices" para evaluar la infraestructura contra controles de seguridad fundamentales, crean una evaluación formal en AWS Audit Manager para recopilar evidencia de cumplimiento, y clasifican los hallazgos usando terminología ISO de auditoría (conformidades, no conformidades y observaciones).

**Parte 3 — Remediación y Evidencia (25 min)**
Los participantes remedian las no conformidades detectadas: cambian el cifrado del bucket S3 de datos personales de SSE-S3 a SSE-KMS para cumplir con el control de claves organizacional (Art. 5.5 Ley 29733 y Lineamientos SeGDi sobre cifrado con claves gestionadas), habilitan Block Public Access en los buckets sin protección contra acceso no autorizado (Art. 5.5 Ley 29733), verifican que AWS Config actualiza el estado de los recursos a "conforme" y generan evidencia de auditoría en Audit Manager.

**Parte 4 — Trazabilidad e Informe (20 min)**
Los participantes cierran el ciclo de auditoría: consultan AWS CloudTrail para demostrar quién realizó cada acción de remediación y cuándo (vinculado con la actualización 2024 sobre notificación a la ANPD en 48 horas), relacionan la trazabilidad con el Art. 5.7 de la Ley 29733 sobre derechos de los ciudadanos sobre sus datos, y completan un informe simplificado de auditoría que documenta hallazgos, remediaciones y estado final de cumplimiento.

---

## Archivos de Soporte

| Archivo | Descripción | Ubicación |
|---------|-------------|-----------|
| [`infra-cumplimiento.yaml`](infraestructura/infra-cumplimiento.yaml) | Plantilla CloudFormation que despliega recursos intencionalmente no conformes para los ejercicios de auditoría | `infraestructura/` |
| [`checklist-normativo.md`](materiales/checklist-normativo.md) | Mapeo de regulación peruana (Ley 29733, Lineamientos SeGDi) con servicios de AWS y estado de cumplimiento | `materiales/` |
| [`plantilla-informe-auditoria.md`](materiales/plantilla-informe-auditoria.md) | Plantilla de informe de auditoría simplificado para documentar hallazgos y remediaciones | `materiales/` |

---

## Solución de Problemas

Si encuentra dificultades durante este laboratorio, consulte la [Guía de Solución de Problemas](TROUBLESHOOTING.md) que contiene soluciones a errores comunes organizados por parte del laboratorio.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM
- Errores de límites de cuota de AWS

---

## Limpieza de Recursos

Al finalizar el laboratorio, siga las instrucciones de la [Guía de Limpieza](limpieza/README.md) para revertir los cambios manuales realizados durante el laboratorio y eliminar la pila de CloudFormation del participante.

⚠️ **IMPORTANTE**: El AWS Config Recorder (habilitado por el instructor) NO debe ser deshabilitado por los participantes. Elimine ÚNICAMENTE los recursos que contengan su sufijo `{nombre-participante}` y revierta los cambios manuales (reglas de Config, evaluaciones de Audit Manager, estándares de Security Hub) antes de eliminar la pila de CloudFormation.

---

## Contenido Adicional

Para profundizar en los temas cubiertos en este laboratorio, consulte los siguientes recursos oficiales de AWS:

- [AWS Config User Guide](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)
- [AWS Security Hub User Guide](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html)
- [AWS Audit Manager User Guide](https://docs.aws.amazon.com/audit-manager/latest/userguide/what-is.html)
- [AWS CloudTrail User Guide](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)
- [AWS Artifact User Guide](https://docs.aws.amazon.com/artifact/latest/ug/what-is-aws-artifact.html)

---

## Contribuciones

Las contribuciones a este laboratorio son bienvenidas. Si encuentra errores, tiene sugerencias de mejora o desea agregar contenido adicional, por favor abra un issue o envíe un pull request en el repositorio del proyecto.

---

## Licencia

Este proyecto está licenciado bajo la Licencia MIT. Copyright © 2026 AMBER CLOUD GLOBAL LLC
