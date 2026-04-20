# 📋 Parte 4: Trazabilidad y Auditoría

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Consultar CloudTrail para Trazabilidad de Remediaciones](#paso-1-consultar-cloudtrail-para-trazabilidad-de-remediaciones)
- [Paso 2: Vincular Trazabilidad con Art. 5.7 Ley 29733](#paso-2-vincular-trazabilidad-con-art-57-ley-29733)
- [Paso 3: Completar Informe Simplificado de Auditoría](#paso-3-completar-informe-simplificado-de-auditoría)
- [Solución de Problemas](#solución-de-problemas)
- [Limpieza de Recursos](#limpieza-de-recursos)

## Tiempo Estimado

~20 minutos

## Objetivos de Aprendizaje

Al completar esta parte, usted será capaz de:

- Consultar AWS CloudTrail para demostrar trazabilidad de las acciones de remediación realizadas en la Parte 3
- Vincular la trazabilidad con los requerimientos normativos de la Ley 29733, específicamente el Art. 5.7 sobre derechos de los ciudadanos sobre sus datos
- Completar un informe simplificado de auditoría de cumplimiento normativo utilizando los datos recopilados a lo largo del laboratorio

## Prerrequisitos

Antes de comenzar, asegúrese de haber completado la [Parte 1: Marco de Auditoría](../parte-1-marco-de-auditoria/README.md), la [Parte 2: Evaluación de Cumplimiento](../parte-2-evaluacion-de-cumplimiento/README.md) y la [Parte 3: Remediación y Evidencia](../parte-3-remediacion-y-evidencia/README.md). Específicamente, debe contar con:

- Las remediaciones de cifrado y Block Public Access completadas en la Parte 3
- La evidencia documentada del estado antes y después de cada remediación
- La evaluación de AWS Audit Manager activa con evidencia recopilada
- Las reglas de AWS Config mostrando los recursos remediados como conformes

## Paso 0: Verificación de Región

Antes de continuar, confirme que está trabajando en la región de AWS correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. Crear recursos en la región incorrecta puede generar confusión y dificultar la limpieza posterior. No intente solucionar este error por su cuenta.

## Paso 1: Consultar CloudTrail para Trazabilidad de Remediaciones

### Contexto Normativo

La **actualización 2024 del reglamento de la Ley 29733** establece que las entidades que tratan datos personales deben **notificar a la Autoridad Nacional de Protección de Datos Personales (ANPD) dentro de un plazo máximo de 48 horas** ante incidentes de seguridad que afecten datos personales. Para poder cumplir con esta obligación de notificación dentro del plazo establecido, es imprescindible contar con un registro completo de trazabilidad que permita identificar rápidamente: quién realizó cada acción, cuándo se realizó y sobre qué recurso se ejecutó.

Sin trazabilidad completa, una entidad no podría reconstruir la secuencia de eventos de un incidente ni proporcionar a la ANPD la información detallada requerida dentro de las 48 horas. AWS CloudTrail proporciona esta trazabilidad al registrar todas las llamadas a la API de AWS, incluyendo las acciones de remediación que usted realizó en la Parte 3.

### Instrucciones

En este paso, consultará el historial de eventos de CloudTrail para identificar las acciones de remediación realizadas en la Parte 3 y demostrar la trazabilidad completa de dichas acciones.

1. Utilice la barra de búsqueda global (parte superior) y escriba `CloudTrail`. Haga clic en el servicio **CloudTrail** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Historial de eventos** (Event history)

3. En el campo de filtro, seleccione **Nombre del evento** (Event name) como criterio de búsqueda

4. Escriba `PutBucketEncryption` en el campo de búsqueda y presione Enter

5. Localice el evento correspondiente a la remediación de cifrado que realizó en la Parte 3. Observe los siguientes datos del evento:
   - **Nombre del evento**: `PutBucketEncryption`
   - **Hora del evento**: Fecha y hora exacta en que se realizó la remediación
   - **Nombre de usuario**: Identidad del usuario que ejecutó la acción
   - **Nombre del recurso**: Bucket S3 sobre el que se aplicó la remediación (`datos-personales-{nombre-participante}`)

6. Haga clic en el evento para ver sus detalles completos. Observe que el registro incluye:
   - La identidad completa del usuario (ARN del usuario IAM o rol asumido)
   - La dirección IP de origen de la solicitud
   - Los parámetros de la solicitud (configuración de cifrado aplicada)

7. Regrese al historial de eventos. Cambie el filtro a **Nombre del evento** y escriba `PutBucketPublicAccessBlock`

8. Localice los eventos correspondientes a la remediación de Block Public Access que realizó en la Parte 3. Debería encontrar al menos dos eventos (uno por cada bucket remediado):
   - Evento para el bucket `datos-personales-{nombre-participante}`
   - Evento para el bucket `documentos-entidad-{nombre-participante}`

9. Para cada evento, verifique que el registro incluye:
   - **Quién**: El usuario que realizó la acción
   - **Cuándo**: La fecha y hora exacta
   - **Qué**: La acción específica (`PutBucketPublicAccessBlock`)
   - **Sobre qué recurso**: El bucket S3 específico

**✓ Verificación**: Confirme que CloudTrail muestra los eventos de remediación con la siguiente información:
- Al menos un evento `PutBucketEncryption` correspondiente a la remediación de cifrado del bucket `datos-personales-{nombre-participante}`
- Al menos dos eventos `PutBucketPublicAccessBlock` correspondientes a la remediación de Block Public Access en ambos buckets
- Cada evento identifica claramente quién realizó la acción, cuándo y sobre qué recurso
- Esta trazabilidad demuestra que la entidad podría reconstruir la secuencia de acciones dentro del plazo de 48 horas exigido por la actualización 2024 de la Ley 29733

⚠️ Si no encuentra eventos de remediación en el historial de CloudTrail, verifique que el filtro de tiempo incluye el período en que realizó las remediaciones de la Parte 3. Si el problema persiste, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md). Si el error está relacionado con permisos de acceso a CloudTrail, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 2: Vincular Trazabilidad con Art. 5.7 Ley 29733

### Contexto Normativo

El **Artículo 5.7 de la Ley 29733** establece que se deben **garantizar los derechos de los ciudadanos sobre sus datos personales**, incluyendo los derechos de **acceso, rectificación y cancelación**. Esto significa que cualquier ciudadano puede solicitar a la entidad información sobre cómo se han tratado sus datos personales, qué acciones se han realizado sobre los recursos que los almacenan, y quién ha tenido acceso a ellos.

Para poder responder a estas solicitudes de manera completa y oportuna, la entidad necesita un registro de auditoría (audit trail) que documente todas las acciones realizadas sobre los recursos que almacenan datos personales. CloudTrail proporciona exactamente esta capacidad: un registro inmutable de todas las operaciones realizadas sobre los buckets S3 que contienen datos personales.

### Instrucciones

En este paso, identificará eventos específicos de CloudTrail que demuestran cómo la trazabilidad soporta el cumplimiento del Art. 5.7 de la Ley 29733.

1. En la consola de CloudTrail, en el **Historial de eventos**, cambie el filtro a **Nombre del recurso** (Resource name)

2. Escriba `datos-personales` en el campo de búsqueda para filtrar todos los eventos relacionados con el bucket que almacena datos personales

3. Revise la lista de eventos. Observe que CloudTrail registra todas las acciones realizadas sobre este recurso, incluyendo:
   - `CreateBucket`: Creación inicial del bucket (por CloudFormation)
   - `PutBucketEncryption`: Habilitación del cifrado (su remediación)
   - `PutBucketPublicAccessBlock`: Habilitación de Block Public Access (su remediación)
   - Cualquier otra operación de lectura o escritura sobre el bucket

4. Identifique cómo estos registros soportan los derechos del Art. 5.7:
   - **Derecho de acceso**: El registro muestra quién ha accedido al recurso que almacena datos personales y cuándo
   - **Derecho de rectificación**: El registro documenta las modificaciones realizadas sobre la configuración del recurso (remediaciones)
   - **Derecho de cancelación**: Si se eliminara el bucket, CloudTrail registraría la acción `DeleteBucket` con la identidad del responsable

5. Anote al menos dos eventos específicos que demuestren la trazabilidad para el informe de auditoría del Paso 3:
   - Evento 1: `PutBucketEncryption` — demuestra que se protegieron los datos personales con cifrado
   - Evento 2: `PutBucketPublicAccessBlock` — demuestra que se bloqueó el acceso público no autorizado a datos personales

**✓ Verificación**: Confirme que:
- El filtro por nombre de recurso muestra múltiples eventos relacionados con el bucket de datos personales
- Puede identificar eventos que demuestran acciones de protección sobre los datos personales (cifrado, bloqueo de acceso público)
- Comprende cómo estos registros permiten a la entidad responder a solicitudes de ciudadanos sobre el tratamiento de sus datos personales, cumpliendo con el Art. 5.7 de la Ley 29733

## Paso 3: Completar Informe Simplificado de Auditoría

### Contexto Normativo

El **Artículo 5.3 de la Ley 29733** establece que la entidad debe realizar una **verificación previa del cumplimiento del proveedor de servicios en la nube** antes de contratar sus servicios. Además, para generar **certificaciones válidas ante terceros** (como la ANPD o auditores externos), es necesario documentar los hallazgos de la auditoría mediante un **informe de auditoría independiente** que demuestre el estado de cumplimiento de la infraestructura.

Este informe es el producto final del ciclo de auditoría que ha ejecutado durante este laboratorio: establecimiento del marco (Parte 1), evaluación automatizada (Parte 2), remediación y evidencia (Parte 3), y ahora documentación formal de los resultados.

### Instrucciones

En este paso, completará el informe simplificado de auditoría utilizando la plantilla proporcionada y los datos recopilados a lo largo del laboratorio.

1. Abra la plantilla de informe de auditoría ubicada en [`../materiales/plantilla-informe-auditoria.md`](../materiales/plantilla-informe-auditoria.md)

2. Cree una copia de la plantilla para completarla con sus datos. Puede copiar el contenido a un editor de texto local o trabajar directamente sobre una copia del archivo.

3. Complete la **Sección 1: Datos de la Entidad** con la siguiente información del contexto del laboratorio:

   | Campo | Valor |
   |-------|-------|
   | **Nombre de la entidad** | Entidad Pública de Ejemplo (contexto del laboratorio) |
   | **Responsable de la auditoría** | Su nombre de participante |
   | **Fecha de la auditoría** | Fecha actual (DD/MM/AAAA) |
   | **Período auditado** | Duración del laboratorio (fecha de hoy) |

4. Complete la **Sección 2: Alcance de la Auditoría**:

   | Campo | Descripción |
   |-------|-------------|
   | **Infraestructura evaluada** | Buckets S3 (datos-personales, documentos-entidad), usuario IAM (auditor), trail de CloudTrail |
   | **Servicios AWS involucrados** | S3, IAM, CloudTrail, AWS Config, Security Hub, Audit Manager, AWS Artifact |
   | **Descripción del alcance** | Evaluación de controles de seguridad y protección de datos personales en la infraestructura de nube de la entidad |

5. Complete la **Sección 3: Marco Normativo Aplicable**:

   | # | Regulación | Artículos/Lineamientos Específicos |
   |---|-----------|-------------------------------------|
   | 1 | Ley 29733 — Ley de Protección de Datos Personales | Art. 5.2, Art. 5.3, Art. 5.5, Art. 5.6, Art. 5.7 |
   | 2 | Lineamientos de Seguridad Digital (SeGDi) | Certificaciones ISO, cifrado con claves gestionadas (KMS), gestión de identidad |
   | 3 | Actualización 2024 — Reglamento Ley 29733 | Notificación a ANPD en 48 horas ante incidentes de seguridad |

6. Complete la **Sección 4: Hallazgos** utilizando la clasificación realizada en la Parte 2:

   **4.1 Conformidades** (controles que cumplen):

   | Control | Recurso | Evidencia |
   |---------|---------|-----------|
   | Certificaciones ISO del proveedor (27001, 27017, 27018) | AWS Artifact | Informes de cumplimiento verificados en Parte 1 |
   | Trail de auditoría activo | trail-cumplimiento-{nombre-participante} | Estado IsLogging: true verificado en consola de CloudTrail |

   **4.2 No Conformidades** (controles que no cumplen — estado inicial):

   | Control | Recurso | Severidad | Acción Correctiva |
   |---------|---------|-----------|-------------------|
   | Cifrado con claves gestionadas (Lineamientos SeGDi — KMS) | datos-personales-{nombre-participante} | Alta | Cambiar cifrado de SSE-S3 a SSE-KMS (clave `aws/s3`) |
   | Block Public Access (Art. 5.5 Ley 29733) | datos-personales-{nombre-participante} | Alta | Habilitar Block Public Access (4 opciones) |
   | Block Public Access (Art. 5.5 Ley 29733) | documentos-entidad-{nombre-participante} | Alta | Habilitar Block Public Access (4 opciones) |

   **4.3 Observaciones** (oportunidades de mejora):

   | Observación | Recomendación |
   |-------------|---------------|
   | Usuario IAM sin MFA habilitado (Lineamientos SeGDi — Identidad) | Implementar política de MFA obligatorio para todos los usuarios con acceso a consola |

7. Complete la **Sección 5: Acciones de Remediación** con las acciones ejecutadas en la Parte 3:

   | No Conformidad | Acción | Responsable | Fecha | Verificación |
   |----------------|--------|-------------|-------|--------------|
   | Cifrado en reposo — datos-personales | Habilitado SSE-KMS (clave `aws/s3`) | Su nombre de participante | Fecha actual | Regla Config: s3-default-encryption-kms → Conforme |
   | Block Public Access — datos-personales | Habilitado Block Public Access | Su nombre de participante | Fecha actual | Regla Config: s3-bucket-level-public-access-prohibited → Conforme |
   | Block Public Access — documentos-entidad | Habilitado Block Public Access | Su nombre de participante | Fecha actual | Regla Config: s3-bucket-level-public-access-prohibited → Conforme |

8. Complete la **Sección 6: Conclusiones** con un resumen ejecutivo:
   - Total de controles evaluados: 5 (cifrado KMS, acceso público x2, MFA, trail de auditoría)
   - Conformidades iniciales: 1 (trail de auditoría)
   - No conformidades detectadas: 3 (cifrado sin KMS, acceso público x2)
   - Observaciones: 1 (MFA no habilitado)
   - No conformidades remediadas: 3
   - Estado final: Cumplimiento parcial — 1 observación pendiente (MFA)

9. Adicionalmente, consulte el [`checklist-normativo.md`](../materiales/checklist-normativo.md) para verificar que todos los controles normativos fueron evaluados durante el laboratorio. Compare cada fila del checklist con los hallazgos documentados en su informe y confirme que no quedó ningún control sin evaluar.

**✓ Verificación**: Confirme que su informe de auditoría está completo:
- Las 6 secciones de la plantilla están completadas con datos del laboratorio
- Los hallazgos reflejan la clasificación realizada en la Parte 2 (conformidades, no conformidades, observaciones)
- Las acciones de remediación corresponden a las ejecutadas en la Parte 3
- Las conclusiones incluyen el resumen cuantitativo de controles evaluados y su estado final
- El checklist normativo confirma que todos los controles regulatorios fueron evaluados

## Solución de Problemas

Si encuentra dificultades durante esta parte del laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM al acceder a CloudTrail
- Errores de permisos al consultar el historial de eventos
- Errores de límites de cuota de AWS

## Limpieza de Recursos

Ha completado todas las partes del laboratorio. Para eliminar los recursos creados durante el laboratorio y evitar sobrecostos, siga las instrucciones de la [Guía de Limpieza](../limpieza/README.md).

⚠️ **Importante**: Asegúrese de seguir el orden indicado en la guía de limpieza. Los cambios manuales (reglas de Config, evaluaciones de Audit Manager, estándares de Security Hub) deben revertirse antes de eliminar la pila de CloudFormation.
