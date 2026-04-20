# Guía de Solución de Problemas — Módulo 3

Esta guía contiene soluciones a errores comunes que pueden surgir durante el laboratorio de Auditoría de Cumplimiento Normativo en AWS. Los escenarios están organizados por parte del laboratorio. Busque el escenario que coincida con su problema y siga los pasos de solución indicados.

---

## Parte 1: Marco de Auditoría

### Error: Fallo en creación de pila CloudFormation (estado `ROLLBACK_COMPLETE` o `CREATE_FAILED`)

**Síntoma**: Al crear la pila `cfn-cumplimiento-{nombre-participante}` en CloudFormation, el estado cambia a `ROLLBACK_COMPLETE` o `CREATE_FAILED` en lugar de `CREATE_COMPLETE`.

**Causas posibles**:
1. Ya existe una pila con el mismo nombre `cfn-cumplimiento-{nombre-participante}` en la cuenta
2. El parámetro `NombreParticipante` contiene caracteres no permitidos (solo se aceptan minúsculas, números y guiones)
3. Su usuario no tiene permisos suficientes para crear uno o más de los recursos definidos en la plantilla (S3, IAM, CloudTrail)
4. Un nombre de bucket S3 ya existe globalmente (los nombres de bucket son únicos a nivel mundial)

**Solución**:
1. Navegue a **CloudFormation** > **Pilas** y seleccione la pila fallida
2. Haga clic en la pestaña **Eventos** para identificar el recurso y el error específico que causó el fallo
3. Verifique que el parámetro `NombreParticipante` contiene únicamente minúsculas, números y guiones
4. Verifique que no existe otra pila con el mismo nombre; si la pila quedó en estado `ROLLBACK_COMPLETE`, elimínela antes de intentar crearla nuevamente
5. Si el error indica un nombre de bucket duplicado, use un sufijo más específico en `NombreParticipante`
6. Si el error es de permisos, notifique al instructor proporcionando el mensaje de error exacto de la pestaña **Eventos**

⚠️ **Importante**: Si recibe un error de permisos, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

---

### Error: No se puede acceder a informes de cumplimiento en AWS Artifact

**Síntoma**: Al navegar a AWS Artifact, no puede acceder a los informes de cumplimiento ISO (ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018) o aparece un error de acceso.

**Causas posibles**:
1. Su usuario no tiene permisos IAM suficientes para acceder a AWS Artifact
2. No ha aceptado el acuerdo de confidencialidad (NDA) requerido por AWS Artifact para descargar informes

**Solución**:
1. Al acceder a un informe por primera vez, AWS Artifact solicita aceptar los términos y condiciones (NDA); lea y acepte los términos para continuar
2. Si después de aceptar los términos sigue sin poder acceder, verifique que está navegando a **AWS Artifact** > **Informes** (Reports) en el panel de navegación de la izquierda
3. Si recibe un error de permisos, notifique al instructor de inmediato

⚠️ **Importante**: Los errores de permisos en AWS Artifact requieren asistencia del instructor. No intente crear políticas IAM adicionales.

---

### Error: Reglas de AWS Config no evalúan recursos

**Síntoma**: Después de crear las reglas de AWS Config (`s3-default-encryption-kms`, `s3-bucket-level-public-access-prohibited`, `iam-user-mfa-enabled`), las reglas muestran el estado "Evaluando..." durante un tiempo prolongado o no muestran resultados de evaluación.

**Causas posibles**:
1. Las reglas de AWS Config necesitan tiempo para completar la evaluación inicial después de ser creadas
2. El AWS Config Recorder no está activo en la cuenta/región (debe ser habilitado por el instructor)
3. Su usuario no tiene permisos suficientes para que Config evalúe los recursos

**Solución**:
1. Espere entre 5 y 10 minutos después de crear las reglas para que Config complete la evaluación inicial
2. Verifique que el AWS Config Recorder está activo: navegue a **AWS Config** > **Configuración** (Settings) y confirme que el grabador está habilitado
3. Si después de 10 minutos las reglas siguen sin evaluar, intente forzar una re-evaluación manual seleccionando la regla y haciendo clic en **Volver a evaluar** (Re-evaluate)
4. Si el Config Recorder no está activo o recibe errores de permisos, notifique al instructor de inmediato

⏱️ **Nota**: Las reglas de AWS Config pueden tardar entre 5 y 10 minutos en completar la evaluación inicial de los recursos.

⚠️ **Importante**: El AWS Config Recorder es un recurso compartido habilitado por el instructor. No intente habilitarlo ni modificarlo por su cuenta.

---

## Parte 2: Evaluación de Cumplimiento

### Error: AWS Security Hub no muestra hallazgos después de habilitarlo

**Síntoma**: Después de habilitar AWS Security Hub con el estándar "AWS Foundational Security Best Practices" (FSBP), el dashboard no muestra hallazgos o el security score no está disponible.

**Causas posibles**:
1. La evaluación inicial de Security Hub tarda entre 15 y 30 minutos en generar hallazgos
2. El estándar "AWS Foundational Security Best Practices" no fue habilitado correctamente
3. Está trabajando en una región diferente a la configurada

**Solución**:
1. Verifique que está en la región correcta (esquina superior derecha de la consola)
2. Navegue a **Security Hub** > **Estándares de seguridad** (Security standards) y confirme que el estándar "AWS Foundational Security Best Practices" aparece como **Habilitado**
3. Si el estándar no está habilitado, habilítelo haciendo clic en **Habilitar** (Enable)
4. Espere entre 15 y 30 minutos para que Security Hub complete la evaluación inicial
5. Mientras espera, continúe con el siguiente paso del laboratorio (configuración de Audit Manager)

⏱️ **Nota**: AWS Security Hub puede tardar entre 15 y 30 minutos en generar hallazgos después de habilitar un estándar de seguridad. No es necesario esperar para continuar con los siguientes pasos.

---

### Error: No se puede crear la evaluación en AWS Audit Manager o la configuración falla

**Síntoma**: Al intentar crear una evaluación en AWS Audit Manager, aparece un error indicando que el servicio no está configurado, que faltan permisos, o la creación de la evaluación falla.

**Causas posibles**:
1. AWS Audit Manager requiere una configuración inicial antes de poder crear evaluaciones
2. Su usuario no tiene permisos suficientes para configurar o usar Audit Manager
3. No se completó el asistente de configuración inicial de Audit Manager

**Solución**:
1. Navegue a **AWS Audit Manager** y verifique si aparece un asistente de configuración inicial
2. Si aparece el asistente, complete la configuración inicial siguiendo las instrucciones en pantalla (seleccionar ubicación de almacenamiento de evidencia)
3. Una vez completada la configuración inicial, intente crear la evaluación nuevamente
4. Si recibe un error de permisos, notifique al instructor de inmediato

⚠️ **Importante**: Si recibe errores de permisos al configurar o usar Audit Manager, notifique al instructor. No intente modificar políticas IAM por su cuenta.

---

## Parte 3: Remediación y Evidencia

### Error: AWS Config no actualiza el estado del recurso después de la remediación

**Síntoma**: Después de habilitar el cifrado en el bucket S3 o activar Block Public Access, la regla de AWS Config sigue mostrando el recurso como "No conforme" (NON_COMPLIANT).

**Causas posibles**:
1. AWS Config necesita tiempo para re-evaluar el recurso después de un cambio de configuración
2. La remediación no se guardó correctamente (el cambio no se aplicó al recurso)
3. La re-evaluación automática aún no se ha ejecutado

**Solución**:
1. Espere entre 5 y 10 minutos para que AWS Config detecte el cambio y re-evalúe el recurso
2. Para acelerar el proceso, fuerce una re-evaluación manual: navegue a **AWS Config** > **Reglas**, seleccione la regla correspondiente y haga clic en **Volver a evaluar** (Re-evaluate)
3. Verifique que la remediación se aplicó correctamente:
   - Para cifrado: navegue al bucket S3 > pestaña **Propiedades** > sección **Cifrado predeterminado** y confirme que muestra un algoritmo de cifrado activo
   - Para Block Public Access: navegue al bucket S3 > pestaña **Permisos** > sección **Bloquear acceso público** y confirme que todas las opciones están habilitadas
4. Si después de 10 minutos y una re-evaluación manual el estado sigue como "No conforme", verifique nuevamente que la remediación fue guardada correctamente

⏱️ **Nota**: AWS Config puede tardar entre 5 y 10 minutos en actualizar el estado de conformidad después de una remediación. Fuerce la re-evaluación manual si necesita verificar el cambio más rápidamente.

---

### Error: No se puede modificar la configuración del bucket S3 (cifrado o Block Public Access)

**Síntoma**: Al intentar habilitar el cifrado en reposo o activar Block Public Access en un bucket S3, aparece un error de "Access Denied" o "Insufficient permissions".

**Causas posibles**:
1. Su usuario no tiene permisos IAM suficientes para modificar la configuración del bucket S3

**Solución**:
1. Verifique que está modificando únicamente los buckets que contienen su sufijo `{nombre-participante}`
2. Si está trabajando con el bucket correcto y recibe un error de permisos, notifique al instructor de inmediato

⚠️ **Importante**: Los errores de permisos al modificar buckets S3 requieren asistencia del instructor. No intente solucionar este error por su cuenta. No modifique buckets que no contengan su sufijo `{nombre-participante}`.

---

## Parte 4: Trazabilidad y Auditoría

### Error: CloudTrail no muestra eventos recientes de remediación

**Síntoma**: Al consultar el historial de eventos de AWS CloudTrail, no aparecen los eventos correspondientes a las acciones de remediación realizadas en la Parte 3 (habilitación de cifrado, activación de Block Public Access).

**Causas posibles**:
1. Los eventos de CloudTrail pueden tardar entre 5 y 15 minutos en aparecer en el historial de eventos
2. El filtro de tiempo seleccionado no incluye el período en que se realizaron las remediaciones
3. Está consultando CloudTrail en una región diferente a donde se realizaron las acciones

**Solución**:
1. Verifique que está en la región correcta (esquina superior derecha de la consola)
2. Navegue a **CloudTrail** > **Historial de eventos** (Event history)
3. Ajuste el filtro de tiempo para incluir el período en que realizó las remediaciones (últimos 30-60 minutos)
4. Utilice filtros por nombre de recurso o tipo de evento para localizar las acciones específicas:
   - Para cifrado S3: busque el evento `PutBucketEncryption`
   - Para Block Public Access: busque el evento `PutBucketPublicAccessBlock`
5. Si los eventos no aparecen, espere 5-15 minutos adicionales y actualice la página (F5)

⏱️ **Nota**: Los eventos de AWS CloudTrail pueden tardar entre 5 y 15 minutos en aparecer en el historial de eventos. Sea paciente y actualice la página periódicamente.

---

## Errores Generales

### Error: Errores de permisos IAM

**Síntoma**: Aparece un mensaje "Access Denied", "Not Authorized" o "Insufficient permissions" al intentar realizar cualquier acción en la consola de AWS.

**Causas posibles**:
1. Su usuario no tiene los permisos necesarios para la acción que intenta realizar
2. Una política de control de servicio (SCP) está bloqueando la acción
3. Está intentando modificar un recurso que no le pertenece (sin su sufijo `{nombre-participante}`)

**Solución**:
1. Verifique que está trabajando únicamente con recursos que contengan su sufijo `{nombre-participante}`
2. No intente solucionar errores de permisos por su cuenta
3. Notifique al instructor de inmediato proporcionando:
   - La acción que intentaba realizar
   - El mensaje de error exacto
   - El nombre del recurso involucrado

⚠️ **Importante**: Los errores de permisos requieren asistencia del instructor. No intente crear políticas adicionales ni modificar configuraciones de seguridad.

---

### Error: Errores de cuotas de AWS

**Síntoma**: Aparece un mensaje indicando que se ha alcanzado el límite de un recurso, como "LimitExceeded", "Maximum number of resources reached" o "You have reached your limit".

**Causas posibles**:
1. La cuenta compartida ha alcanzado el límite de recursos permitidos para un servicio específico
2. Múltiples participantes han creado recursos que en conjunto exceden la cuota de la cuenta

**Solución**:
1. No intente solucionar este error por su cuenta
2. Notifique al instructor de inmediato indicando:
   - El tipo de recurso que intentaba crear
   - El servicio de AWS involucrado
   - El mensaje de error exacto
3. El instructor puede solicitar un aumento de cuota o liberar recursos no utilizados

⚠️ **Importante**: Los errores de cuotas requieren intervención del instructor. No elimine recursos de otros participantes para liberar espacio.

---

### Error: Región incorrecta

**Síntoma**: No encuentra los recursos creados previamente, o los servicios muestran listas vacías cuando deberían tener recursos configurados.

**Causas posibles**:
1. Cambió de región accidentalmente durante el laboratorio
2. No verificó la región al inicio de la parte actual (Paso 0)
3. Abrió una nueva pestaña del navegador que cargó una región diferente

**Solución**:
1. Verifique la región actual en la esquina superior derecha de la consola de AWS
2. Confirme con el instructor cuál es la región correcta para el laboratorio
3. Haga clic en el selector de región y seleccione la región indicada
4. Actualice la página (F5) para ver los recursos de la región correcta
