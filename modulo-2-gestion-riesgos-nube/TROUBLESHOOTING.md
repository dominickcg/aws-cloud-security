# Guía de Solución de Problemas - Gestión de Riesgos en la Nube

Esta guía contiene soluciones a errores comunes que pueden surgir durante las partes del laboratorio de Gestión de Riesgos en la Nube. Busque el escenario que coincida con su problema y siga los pasos de solución indicados.

---

## Parte 1: Establecimiento del Contexto (CloudFormation)

### Error: Fallo en creación de pila CloudFormation (estado `ROLLBACK_COMPLETE` o `CREATE_FAILED`)

**Síntoma**: Al crear la pila `cfn-tribunal-{nombre-participante}` en CloudFormation, el estado cambia a `ROLLBACK_COMPLETE` o `CREATE_FAILED` en lugar de `CREATE_COMPLETE`.

**Causas posibles**:
1. Ya existe una pila con el mismo nombre `cfn-tribunal-{nombre-participante}` en la cuenta
2. Su usuario no tiene permisos suficientes para crear uno o más de los recursos definidos en la plantilla (ALB, EC2, RDS, S3, Lambda, KMS, CloudTrail)
3. Se ha excedido la cuota de algún recurso en la cuenta compartida (instancias EC2, bases de datos RDS, buckets S3)
4. Los parámetros de red ingresados (VPC ID, Subnet IDs) son incorrectos o no existen en la región seleccionada

**Solución**:
1. Navegue a **CloudFormation** > **Pilas** y seleccione la pila fallida
2. Haga clic en la pestaña **Eventos** para identificar el recurso y el error específico que causó el fallo
3. Verifique que el nombre de la pila incluye su sufijo `{nombre-participante}` y que no existe otra pila con el mismo nombre
4. Verifique que los valores de los parámetros de red coinciden con los proporcionados por el instructor
5. Si la pila quedó en estado `ROLLBACK_COMPLETE`, elimínela antes de intentar crearla nuevamente
6. Si el error persiste, notifique al instructor proporcionando el mensaje de error exacto de la pestaña **Eventos**

⚠️ **Importante**: No intente modificar los parámetros de red ni crear recursos de red manualmente. Los valores correctos serán proporcionados por el instructor.

---

### Error: Parámetros de red incorrectos (IDs de VPC o subredes no válidos)

**Síntoma**: La pila de CloudFormation falla al crear recursos que dependen de la VPC o las subredes, mostrando errores como "The subnet ID does not exist", "The vpc ID does not exist" o "Value for parameter groupId is invalid".

**Causas posibles**:
1. Se ingresó un ID de VPC o subred que no existe en la región actual
2. Las subredes seleccionadas no pertenecen a la VPC indicada por el instructor
3. Se confundieron los IDs de las subredes públicas, privadas EC2 y privada RDS al ingresarlos en los parámetros

**Solución**:
1. Confirme con el instructor los valores exactos de los parámetros de red: VPC ID, IDs de subredes públicas, IDs de subredes privadas EC2, ID de subred privada RDS y nombre del bucket de staging
2. Verifique que está trabajando en la región correcta (esquina superior derecha de la consola)
3. Elimine la pila fallida navegando a **CloudFormation** > **Pilas**, seleccionando la pila y haciendo clic en **Eliminar**
4. Vuelva a crear la pila con los valores correctos proporcionados por el instructor

---

### Error: Timeout en creación de RDS

**Síntoma**: La pila de CloudFormation permanece en estado `CREATE_IN_PROGRESS` durante más de 20 minutos, y en la pestaña **Eventos** se observa que el recurso de la base de datos RDS lleva mucho tiempo en creación.

**Causas posibles**:
1. La creación de instancias RDS normalmente tarda entre 10 y 15 minutos
2. La carga del servicio RDS en la región puede causar tiempos de creación más largos

**Solución**:
1. Espere hasta 25 minutos antes de considerar que hay un problema real
2. Verifique en la pestaña **Eventos** de la pila que no hay errores, solo eventos de creación en progreso
3. Si después de 25 minutos la pila sigue en `CREATE_IN_PROGRESS` sin errores, continúe esperando
4. Si aparece un error en la pestaña **Eventos**, notifique al instructor

⏱️ **Nota**: La base de datos RDS puede tardar entre 10 y 15 minutos en estar disponible. Las instancias EC2 dependen de RDS y se crearán después de que la base de datos esté lista.

---

### Error: Portal web no accesible vía ALB (timeout o error de conexión)

**Síntoma**: Al acceder a la URL del ALB obtenida desde los Outputs de la pila de CloudFormation, el navegador muestra un error de timeout, "Este sitio no se puede alcanzar" o "Connection refused".

**Causas posibles**:
1. La pila de CloudFormation aún está en proceso de creación y los recursos no están completamente disponibles
2. Las instancias EC2 no han completado la ejecución del script UserData (instalación de Apache y la aplicación web)
3. Las instancias EC2 aparecen como no saludables en el Target Group del ALB

**Solución**:
1. Verifique que la pila de CloudFormation está en estado `CREATE_COMPLETE` en la consola de **CloudFormation**
2. Navegue a **EC2** > **Grupos de destino** (Target Groups), seleccione el grupo de destino de su pila y verifique que las instancias aparecen como **healthy**
3. Si las instancias aparecen como **unhealthy**, espere unos minutos adicionales para que las comprobaciones de estado se completen

⏱️ **Nota**: Después de que la pila alcance `CREATE_COMPLETE`, las instancias EC2 necesitan tiempo adicional (2-5 minutos) para ejecutar el script UserData e iniciar Apache. Si después de 30 minutos la aplicación sigue sin responder, notifique al instructor.

---

### Error: Fallo en eliminación de pila (estado `DELETE_FAILED`)

**Síntoma**: Al intentar eliminar la pila `cfn-tribunal-{nombre-participante}`, el estado cambia a `DELETE_FAILED` en lugar de `DELETE_COMPLETE`.

**Causas posibles**:
1. No se revirtieron los cambios manuales realizados durante el laboratorio (secreto en Secrets Manager, Web ACL de WAF, plan de Backup, regla de EventBridge, tópico SNS)
2. Un bucket S3 con Object Lock tiene objetos con retención activa que no pueden eliminarse
3. Existen dependencias externas que impiden la eliminación de algún recurso

**Solución**:
1. Verifique que revirtió todos los cambios manuales antes de eliminar la pila (consulte la [Guía de Limpieza](limpieza/README.md))
2. Navegue a **CloudFormation** > **Pilas**, seleccione la pila fallida y revise la pestaña **Eventos** para identificar el recurso que causó el fallo
3. Reintente la eliminación haciendo clic en **Eliminar** nuevamente
4. Si la eliminación sigue fallando, notifique al instructor proporcionando el mensaje de error exacto

⚠️ **Importante**: Es fundamental revertir los cambios manuales (Secrets Manager, WAF, Backup, EventBridge, SNS) antes de eliminar la pila. De lo contrario, CloudFormation no podrá eliminar los recursos correctamente.

---

## Parte 2: Identificación de Riesgos (Config, Inspector, Macie)

### Error: AWS Config no muestra reglas de conformidad

**Síntoma**: Al navegar a la consola de AWS Config, la sección de reglas aparece vacía o no muestra las reglas esperadas (`rds-storage-encrypted`, `rds-multi-az-support`, `s3-bucket-public-read-prohibited`, `restricted-common-ports`).

**Causas posibles**:
1. Está trabajando en una región diferente a la configurada por el instructor
2. El instructor aún no ha desplegado la plantilla de infraestructura del instructor
3. Las reglas de Config necesitan tiempo para evaluar los recursos después del despliegue

**Solución**:
1. Verifique que está en la región correcta (esquina superior derecha de la consola)
2. Navegue a **AWS Config** > **Reglas** en el panel de navegación de la izquierda
3. Si las reglas existen pero no muestran evaluaciones, espere 5-10 minutos para que Config evalúe los recursos
4. Si las reglas no existen, notifique al instructor para que verifique el despliegue de la plantilla del instructor

⏱️ **Nota**: Las reglas de AWS Config pueden tardar entre 5 y 10 minutos en completar la evaluación inicial de los recursos después del despliegue de la pila del participante.

---

### Error: Amazon Inspector no muestra hallazgos

**Síntoma**: Al navegar a la consola de Amazon Inspector, la lista de hallazgos aparece vacía o no muestra vulnerabilidades para las instancias EC2 o la función Lambda del participante.

**Causas posibles**:
1. Amazon Inspector necesita tiempo para completar el escaneo inicial de las instancias EC2 y funciones Lambda
2. El servicio Inspector no fue habilitado correctamente por la plantilla del instructor
3. Está buscando hallazgos en una región diferente

**Solución**:
1. Verifique que está en la región correcta (esquina superior derecha de la consola)
2. Navegue a **Amazon Inspector** > **Hallazgos** (Findings) en el panel de navegación de la izquierda
3. Espere al menos 10-15 minutos después del despliegue de la pila del participante para que Inspector complete el escaneo
4. Si después de 15 minutos no aparecen hallazgos, notifique al instructor

⏱️ **Nota**: Amazon Inspector puede tardar entre 10 y 15 minutos en generar hallazgos después de que las instancias EC2 estén en ejecución. Sea paciente antes de reportar un problema.

---

### Error: Amazon Macie no muestra resultados de descubrimiento

**Síntoma**: Al navegar a la consola de Amazon Macie, no se muestran resultados de descubrimiento automático de datos sensibles en los buckets S3 del participante.

**Causas posibles**:
1. El descubrimiento automático de Macie puede tardar varias horas en completar el análisis inicial
2. Macie no fue habilitado correctamente o el descubrimiento automático no está activo
3. Los datos de ejemplo (PII ficticia) no fueron copiados correctamente a los buckets S3 del participante

**Solución**:
1. Verifique que está en la región correcta (esquina superior derecha de la consola)
2. Navegue a **Amazon Macie** > **Resumen** (Summary) para verificar que el servicio está habilitado
3. Verifique que el descubrimiento automático está activo en **Configuración** (Settings) > **Descubrimiento automático de datos sensibles** (Automated sensitive data discovery)
4. Si Macie está habilitado pero no muestra resultados, es posible que el análisis aún esté en progreso; espere y vuelva a verificar más tarde
5. Si el servicio no está habilitado, notifique al instructor

⏱️ **Nota**: El descubrimiento automático de Amazon Macie puede tardar entre 15 minutos y varias horas en generar resultados. Durante el laboratorio, el instructor puede indicar los hallazgos esperados si Macie aún no ha completado el análisis.

---

## Parte 3: Análisis de Riesgos (Security Hub)

### Error: AWS Security Hub no muestra hallazgos consolidados

**Síntoma**: Al navegar a la consola de AWS Security Hub, el dashboard no muestra hallazgos de Config, Inspector o Macie, o el security score aparece como no disponible.

**Causas posibles**:
1. Security Hub necesita tiempo para consolidar hallazgos de los servicios integrados
2. Los servicios de seguridad (Config, Inspector, Macie) aún no han generado hallazgos
3. Está trabajando en una región diferente a la configurada

**Solución**:
1. Verifique que está en la región correcta (esquina superior derecha de la consola)
2. Navegue a **AWS Security Hub** > **Hallazgos** (Findings) en el panel de navegación de la izquierda
3. Verifique que las integraciones están activas en **Integraciones** (Integrations): Config, Inspector y Macie deben aparecer como habilitadas
4. Si los hallazgos no aparecen, espere 10-15 minutos para que Security Hub consolide la información
5. Si después de esperar los hallazgos siguen sin aparecer, notifique al instructor

⏱️ **Nota**: AWS Security Hub puede tardar entre 5 y 15 minutos en consolidar hallazgos de los servicios integrados. El security score contra el estándar AWS Foundational Security Best Practices puede tardar más en calcularse.

---

## Parte 5: Tratamiento de Riesgos (Secrets Manager, WAF, Object Lock, Backup)

### Error: No se puede crear el secreto en AWS Secrets Manager

**Síntoma**: Al intentar crear el secreto `secreto-rds-{nombre-participante}` en AWS Secrets Manager, aparece un error de permisos o un error indicando que ya existe un secreto con ese nombre.

**Causas posibles**:
1. Ya existe un secreto con el nombre `secreto-rds-{nombre-participante}` (posiblemente de un intento anterior)
2. Su usuario no tiene permisos suficientes para crear secretos en Secrets Manager
3. Un secreto eliminado recientemente con el mismo nombre está en período de recuperación (Secrets Manager retiene secretos eliminados durante 7-30 días)

**Solución**:
1. Navegue a **AWS Secrets Manager** > **Secretos** en el panel de navegación de la izquierda
2. Busque si ya existe un secreto con el nombre `secreto-rds-{nombre-participante}`
3. Si el secreto ya existe y fue creado por usted, continúe con el siguiente paso del laboratorio
4. Si necesita recrear el secreto, elimine el existente primero (seleccione el secreto > **Acciones** > **Eliminar secreto** con período de espera mínimo)
5. Si recibe un error de permisos, notifique al instructor de inmediato

⚠️ **Importante**: No modifique ni elimine secretos que no contengan su sufijo `{nombre-participante}`.

---

### Error: No se puede crear la Web ACL en AWS WAF

**Síntoma**: Al intentar crear la Web ACL `waf-tribunal-{nombre-participante}` en AWS WAF, aparece un error de permisos, un error de cuota o la Web ACL no se crea correctamente.

**Causas posibles**:
1. Se ha excedido la cuota de Web ACLs en la cuenta compartida
2. Su usuario no tiene permisos suficientes para crear recursos de WAF
3. Ya existe una Web ACL con el mismo nombre
4. Está creando la Web ACL en el scope incorrecto (debe ser Regional, no CloudFront)

**Solución**:
1. Navegue a **AWS WAF** > **Web ACLs** en el panel de navegación de la izquierda
2. Asegúrese de que la región seleccionada sea la correcta y que está en la pestaña **Regional** (no CloudFront)
3. Verifique que no existe ya una Web ACL con el nombre `waf-tribunal-{nombre-participante}`
4. Si recibe un error de cuota, notifique al instructor de inmediato
5. Si recibe un error de permisos, notifique al instructor de inmediato

⚠️ **Importante**: No modifique Web ACLs que no contengan su sufijo `{nombre-participante}`. Estos pueden pertenecer a otros participantes.

---

### Error: No se puede asociar la Web ACL al ALB

**Síntoma**: Al intentar asociar la Web ACL `waf-tribunal-{nombre-participante}` al Application Load Balancer del portal, aparece un error o el ALB no aparece en la lista de recursos disponibles.

**Causas posibles**:
1. El ALB ya tiene otra Web ACL asociada
2. Está buscando el ALB en una región diferente
3. El ALB no fue creado correctamente por la pila de CloudFormation

**Solución**:
1. Verifique que está en la región correcta
2. En la Web ACL, navegue a la pestaña **Recursos de AWS asociados** (Associated AWS resources) y haga clic en **Agregar recursos de AWS** (Add AWS resources)
3. Seleccione **Application Load Balancer** como tipo de recurso y busque el ALB de su pila
4. Si el ALB no aparece, verifique que la pila de CloudFormation está en estado `CREATE_COMPLETE`
5. Si el problema persiste, notifique al instructor

---

### Error: S3 Object Lock no permite configurar retención

**Síntoma**: Al intentar configurar la retención de Object Lock en el bucket de resoluciones, aparece un error indicando que Object Lock no está habilitado o que no se puede modificar la configuración.

**Causas posibles**:
1. Object Lock debe habilitarse al momento de crear el bucket (ya está habilitado por la plantilla CloudFormation)
2. Está intentando configurar Object Lock en el bucket incorrecto (debe ser el bucket de resoluciones, no el de documentos)
3. La configuración de retención por defecto requiere especificar modo y período

**Solución**:
1. Navegue a **Amazon S3** y seleccione el bucket de resoluciones de su pila (el nombre contiene `resoluciones` y su sufijo `{nombre-participante}`)
2. Haga clic en la pestaña **Propiedades** (Properties)
3. Desplácese hasta la sección **Object Lock** y verifique que está habilitado
4. Configure la retención por defecto especificando el modo **Compliance** y el período de retención
5. Si Object Lock no está habilitado, verifique que está trabajando con el bucket correcto

---

### Error: No se puede crear el plan de backup en AWS Backup

**Síntoma**: Al intentar crear el plan de backup `backup-tribunal-{nombre-participante}` en AWS Backup, aparece un error de permisos o el servicio no permite crear el plan.

**Causas posibles**:
1. Su usuario no tiene permisos suficientes para crear planes de backup
2. Ya existe un plan de backup con el mismo nombre
3. La instancia RDS no está disponible como recurso asignable

**Solución**:
1. Navegue a **AWS Backup** > **Planes de backup** (Backup plans) en el panel de navegación de la izquierda
2. Verifique que no existe ya un plan con el nombre `backup-tribunal-{nombre-participante}`
3. Si el plan ya existe, continúe con el siguiente paso del laboratorio
4. Si recibe un error de permisos, notifique al instructor de inmediato
5. Al asignar recursos, busque la instancia RDS de su pila por su identificador (disponible en los Outputs de la pila)

---

## Parte 6: Comunicación del Riesgo (SNS, EventBridge)

### Error: No se puede crear el tópico SNS

**Síntoma**: Al intentar crear el tópico SNS `sns-seguridad-{nombre-participante}`, aparece un error de permisos o de cuota.

**Causas posibles**:
1. Se ha excedido la cuota de tópicos SNS en la cuenta compartida
2. Su usuario no tiene permisos suficientes para crear tópicos SNS
3. Ya existe un tópico con el mismo nombre

**Solución**:
1. Navegue a **Amazon SNS** > **Temas** (Topics) en el panel de navegación de la izquierda
2. Verifique que no existe ya un tópico con el nombre `sns-seguridad-{nombre-participante}`
3. Si el tópico ya existe, continúe con la suscripción de email
4. Si recibe un error de cuota o permisos, notifique al instructor de inmediato

---

### Error: No se recibe el email de confirmación de suscripción SNS

**Síntoma**: Después de suscribir su email al tópico SNS, no recibe el email de confirmación de suscripción.

**Causas posibles**:
1. El email de confirmación fue enviado a la carpeta de spam o correo no deseado
2. La dirección de email ingresada tiene un error tipográfico
3. El servicio SNS tiene un retraso en el envío

**Solución**:
1. Revise la carpeta de spam o correo no deseado de su email
2. Espere 2-3 minutos y vuelva a verificar
3. Si no recibe el email, navegue a **Amazon SNS** > **Suscripciones** (Subscriptions) y verifique que la suscripción aparece con estado **Pendiente de confirmación** (Pending confirmation)
4. Si la dirección de email es incorrecta, elimine la suscripción y cree una nueva con la dirección correcta
5. Si el email sigue sin llegar después de 5 minutos, notifique al instructor

---

### Error: No se puede crear la regla de EventBridge

**Síntoma**: Al intentar crear la regla `regla-hallazgos-{nombre-participante}` en Amazon EventBridge, aparece un error de permisos o la regla no se crea correctamente.

**Causas posibles**:
1. Su usuario no tiene permisos suficientes para crear reglas en EventBridge
2. El patrón de eventos (event pattern) tiene un formato JSON incorrecto
3. Ya existe una regla con el mismo nombre

**Solución**:
1. Navegue a **Amazon EventBridge** > **Reglas** (Rules) en el panel de navegación de la izquierda
2. Verifique que no existe ya una regla con el nombre `regla-hallazgos-{nombre-participante}`
3. Al definir el patrón de eventos, asegúrese de que el JSON es válido y filtra por hallazgos de Security Hub con severidad CRITICAL o HIGH
4. Si recibe un error de permisos, notifique al instructor de inmediato

---

### Error: La regla de EventBridge no dispara notificaciones

**Síntoma**: La regla de EventBridge está creada y activa, pero no se reciben notificaciones por email cuando hay hallazgos de alta severidad en Security Hub.

**Causas posibles**:
1. La suscripción SNS no fue confirmada (el email de confirmación no fue aceptado)
2. El patrón de eventos de la regla no coincide con los eventos generados por Security Hub
3. El destino (target) de la regla no está configurado correctamente para apuntar al tópico SNS
4. No hay hallazgos nuevos de severidad CRITICAL o HIGH desde que se creó la regla

**Solución**:
1. Verifique que la suscripción SNS está en estado **Confirmada** (Confirmed) en **Amazon SNS** > **Suscripciones**
2. Verifique que el destino de la regla apunta al tópico SNS correcto (`sns-seguridad-{nombre-participante}`)
3. Revise el patrón de eventos de la regla para confirmar que filtra correctamente por `source: aws.securityhub` y severidad CRITICAL/HIGH
4. Si todo está configurado correctamente, espere a que se generen nuevos hallazgos o notifique al instructor

---

## Parte 7: Monitoreo y Revisión (GuardDuty)

### Error: Amazon GuardDuty no muestra hallazgos

**Síntoma**: Al navegar a la consola de Amazon GuardDuty, la lista de hallazgos aparece vacía o no muestra los sample findings esperados.

**Causas posibles**:
1. Los sample findings no fueron generados correctamente por la plantilla del instructor
2. Está trabajando en una región diferente a la configurada
3. GuardDuty no fue habilitado correctamente

**Solución**:
1. Verifique que está en la región correcta (esquina superior derecha de la consola)
2. Navegue a **Amazon GuardDuty** > **Hallazgos** (Findings) en el panel de navegación de la izquierda
3. Verifique que GuardDuty está habilitado revisando la página de **Configuración** (Settings)
4. Si GuardDuty está habilitado pero no muestra hallazgos, notifique al instructor para que regenere los sample findings

---

### Error: El pipeline completo no funciona (GuardDuty → Security Hub → EventBridge → SNS)

**Síntoma**: Los hallazgos de GuardDuty aparecen en la consola de GuardDuty pero no generan notificaciones por email a través del pipeline configurado en la Parte 6.

**Causas posibles**:
1. Los hallazgos de GuardDuty no se están enviando a Security Hub (integración no activa)
2. La regla de EventBridge no captura los hallazgos consolidados en Security Hub
3. La suscripción SNS no está confirmada
4. Los hallazgos de GuardDuty no tienen severidad CRITICAL o HIGH (la regla de EventBridge filtra por severidad)

**Solución**:
1. Verifique en **AWS Security Hub** > **Integraciones** que GuardDuty aparece como integración activa
2. Verifique en **AWS Security Hub** > **Hallazgos** que los hallazgos de GuardDuty aparecen consolidados
3. Verifique que la regla de EventBridge está activa y su patrón de eventos es correcto
4. Verifique que la suscripción SNS está confirmada
5. Si todos los componentes están configurados correctamente pero las notificaciones no llegan, notifique al instructor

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

### Error: Errores de cuotas

**Síntoma**: Aparece un mensaje indicando que se ha alcanzado el límite de un recurso, como "LimitExceeded", "Maximum number of resources reached" o "You have reached your limit of X".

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

**Síntoma**: No encuentra los recursos creados previamente, o los recursos del instructor no aparecen en la consola. Los servicios muestran listas vacías cuando deberían tener recursos.

**Causas posibles**:
1. Cambió de región accidentalmente durante el laboratorio
2. No verificó la región al inicio de la parte actual (Paso 0)
3. Abrió una nueva pestaña del navegador que cargó una región diferente

**Solución**:
1. Verifique la región actual en la esquina superior derecha de la consola de AWS
2. Confirme con el instructor cuál es la región correcta para el laboratorio
3. Haga clic en el selector de región y seleccione la región indicada
4. Actualice la página (F5) para ver los recursos de la región correcta

---

### Error: Recurso con nombre duplicado

**Síntoma**: Al crear un recurso (secreto, Web ACL, plan de backup, tópico SNS, regla EventBridge), aparece un error indicando que ya existe un recurso con el mismo nombre.

**Causas posibles**:
1. Ya ejecutó este paso anteriormente y el recurso fue creado exitosamente
2. Un intento anterior parcialmente exitoso dejó el recurso creado

**Solución**:
1. Navegue al servicio correspondiente y busque el recurso con su nombre (incluyendo su sufijo `{nombre-participante}`)
2. Si el recurso existe y fue creado por usted, continúe con el siguiente paso del laboratorio
3. Si necesita recrear el recurso, primero elimine el existente y luego créelo nuevamente
4. Verifique que está usando su sufijo `{nombre-participante}` correcto en el nombre del recurso

⚠️ **Importante**: Nunca modifique ni elimine recursos que no contengan su sufijo `{nombre-participante}`. Estos pueden pertenecer a otros participantes o ser recursos compartidos del instructor.
