# Guía de Solución de Problemas - Día 1: Ciberseguridad y Seguridad en AWS

Esta guía contiene soluciones a errores comunes que pueden surgir durante los laboratorios del Día 1. Busque el escenario que coincida con su problema y siga los pasos de solución indicados.

---

## Lab 1.1: Gestión de Identidad y Acceso con AWS IAM

### Error: Acceso denegado al crear recursos IAM

**Síntoma**: Al intentar crear una política, usuario o rol en IAM, aparece un mensaje de error con el texto "AccessDenied" o "You are not authorized to perform this operation".

**Causas posibles**:
1. Su usuario de la consola no tiene permisos suficientes para crear recursos IAM
2. Existe una política de permisos (Permission Boundary) que restringe las acciones disponibles
3. Existe una política de control de servicio (SCP) a nivel de organización que bloquea la acción

**Solución**:
1. No intente solucionar este error por su cuenta
2. Notifique al instructor de inmediato proporcionando el mensaje de error exacto
3. El instructor verificará los permisos de su usuario y ajustará la configuración si es necesario

⚠️ **Importante**: Los errores de permisos IAM requieren intervención del instructor. No intente crear políticas alternativas ni modificar permisos existentes.

---

### Error: La política no aparece en IAM Policy Simulator

**Síntoma**: Al acceder a IAM Policy Simulator y seleccionar el rol `iam-cross-account-role-{nombre-participante}`, la política `iam-legacy-admin-policy-{nombre-participante}` no aparece en la lista de políticas cargadas.

**Causas posibles**:
1. La política no fue adjuntada correctamente al rol en el Paso 4
2. Se seleccionó un rol diferente en el simulador
3. La consola no ha actualizado la información (caché del navegador)

**Solución**:
1. Regrese a la consola de IAM y navegue a **Roles**
2. Busque y seleccione el rol `iam-cross-account-role-{nombre-participante}`
3. En la pestaña **Permisos**, verifique que la política `iam-legacy-admin-policy-{nombre-participante}` aparece listada
4. Si la política no está adjunta, repita el Paso 4 del laboratorio para adjuntarla
5. Si la política sí está adjunta, actualice la página del Policy Simulator (F5) y seleccione nuevamente el rol correcto

---

### Error: IAM Access Analyzer no muestra hallazgos

**Síntoma**: Después de crear el analizador con Unused Access habilitado, la lista de hallazgos aparece vacía o no muestra los hallazgos esperados para `ec2:*` e `iam:*`.

**Causas posibles**:
1. El análisis aún no ha finalizado; el escaneo inicial puede tardar varios minutos
2. El analizador fue creado sin la opción de Unused Access habilitada
3. El periodo de análisis de acceso no utilizado no ha acumulado datos suficientes

**Solución**:
1. Espere al menos 5-10 minutos después de crear el analizador para que el escaneo inicial se complete
2. Verifique que el analizador fue creado con la configuración correcta:
   - Navegue a **IAM** > **Access Analyzer** en el panel izquierdo
   - Seleccione su analizador y confirme que el tipo incluye análisis de acceso no utilizado
3. Si el analizador no tiene la configuración correcta, elimínelo y repita el Paso 6 del laboratorio
4. Si después de esperar los hallazgos siguen sin aparecer, notifique al instructor

⏱️ **Nota**: El análisis de acceso no utilizado puede tardar entre 2 y 30 minutos dependiendo de la carga del servicio. Sea paciente antes de reportar un problema.

---

### Error: No se puede eliminar el rol (tiene políticas adjuntas)

**Síntoma**: Al intentar eliminar el rol `iam-cross-account-role-{nombre-participante}`, aparece un error indicando que el rol tiene políticas adjuntas y no puede ser eliminado.

**Causas posibles**:
1. No se desvinculó la política del rol antes de intentar eliminarlo
2. El rol tiene políticas inline además de las políticas administradas

**Solución**:
1. Navegue a **IAM** > **Roles** y seleccione el rol `iam-cross-account-role-{nombre-participante}`
2. En la pestaña **Permisos**, identifique todas las políticas adjuntas
3. Para cada política administrada adjunta:
   - Seleccione la política
   - Haga clic en **Eliminar** o **Desvincular** (Detach)
4. Verifique que la pestaña **Permisos** no muestra ninguna política adjunta
5. Ahora proceda a eliminar el rol

⚠️ **Recuerde**: Siempre siga el orden de limpieza indicado en el laboratorio: primero desvincular políticas, luego eliminar el rol.

---

### Error: Recurso con nombre duplicado

**Síntoma**: Al crear una política, usuario o rol, aparece un error indicando que ya existe un recurso con el mismo nombre (EntityAlreadyExists).

**Causas posibles**:
1. Ya ejecutó este paso anteriormente y el recurso fue creado exitosamente
2. Otro participante usó un nombre similar sin incluir su sufijo correcto
3. Un intento anterior parcialmente exitoso dejó el recurso creado

**Solución**:
1. Navegue al servicio correspondiente en la consola de IAM (**Políticas**, **Usuarios** o **Roles**)
2. Busque el recurso con su nombre (incluyendo su sufijo `{nombre-participante}`)
3. Si el recurso existe y fue creado por usted, continúe con el siguiente paso del laboratorio
4. Si necesita recrear el recurso, primero elimine el existente siguiendo el orden de dependencias y luego créelo nuevamente
5. Verifique que está usando su sufijo `{nombre-participante}` correcto en el nombre del recurso

⚠️ **Importante**: Nunca modifique ni elimine recursos que no contengan su sufijo `{nombre-participante}`. Estos pueden pertenecer a otros participantes o ser recursos compartidos del instructor.

---

### Error: Trust Policy con ARN incorrecto

**Síntoma**: Al crear el rol con la Trust Policy, aparece un error de validación del documento JSON, o el rol se crea pero el usuario `iam-junior-auditor-{nombre-participante}` no puede asumir el rol.

**Causas posibles**:
1. El `ACCOUNT_ID` no fue reemplazado por el ID real de la cuenta AWS
2. El `{nombre-participante}` en el ARN del Principal no coincide con el nombre del usuario IAM creado
3. El formato del ARN es incorrecto (faltan caracteres o tiene espacios adicionales)
4. Se copió el JSON con formato incorrecto (comillas tipográficas en lugar de comillas rectas)

**Solución**:
1. Obtenga el ID de la cuenta AWS:
   - Haga clic en su nombre de usuario en la esquina superior derecha de la consola
   - El ID de la cuenta aparece en el menú desplegable (12 dígitos numéricos)
2. Verifique que el ARN en la Trust Policy tiene el formato correcto:
   - `arn:aws:iam::ACCOUNT_ID:user/iam-junior-auditor-{nombre-participante}`
   - Reemplace `ACCOUNT_ID` con los 12 dígitos de su cuenta (sin guiones)
   - Reemplace `{nombre-participante}` con su identificador exacto
3. Asegúrese de que el nombre del usuario en el ARN coincide exactamente con el usuario creado en el Paso 2
4. Si el rol ya fue creado con un ARN incorrecto, edite la Trust Policy del rol:
   - Navegue a **IAM** > **Roles** > seleccione su rol
   - En la pestaña **Relaciones de confianza**, haga clic en **Editar política de confianza**
   - Corrija el ARN y guarde los cambios

---

## Lab 1.2: Protección de Infraestructura con AWS WAF y AWS Network Firewall

### Error: Fallo en creación de pila CloudFormation (estado `ROLLBACK_COMPLETE` o `CREATE_FAILED`)

**Síntoma**: Al crear la pila `cfn-infra-segura-{nombre-participante}` en CloudFormation, el estado cambia a `ROLLBACK_COMPLETE` o `CREATE_FAILED` en lugar de `CREATE_COMPLETE`.

**Causas posibles**:
1. Ya existe una pila con el mismo nombre `cfn-infra-segura-{nombre-participante}` en la cuenta
2. Su usuario no tiene permisos suficientes para crear uno o más de los recursos definidos en la plantilla (EC2, RDS, WAF, Network Firewall, IAM)
3. Se ha excedido la cuota de algún recurso en la cuenta compartida (instancias EC2, bases de datos RDS, WebACLs de WAF)
4. Los parámetros de red ingresados (VPC ID, Subnet IDs, IGW ID) son incorrectos o no existen en la región seleccionada

**Solución**:
1. Navegue a **CloudFormation** > **Pilas** y seleccione la pila fallida
2. Haga clic en la pestaña **Eventos** para identificar el recurso y el error específico que causó el fallo
3. Verifique que el nombre de la pila incluye su sufijo `{nombre-participante}` y que no existe otra pila con el mismo nombre
4. Verifique que los valores de los parámetros de red coinciden con los proporcionados por el instructor
5. Si la pila quedó en estado `ROLLBACK_COMPLETE`, elimínela antes de intentar crearla nuevamente
6. Si el error persiste, notifique al instructor proporcionando el mensaje de error exacto de la pestaña **Eventos**

⚠️ **Importante**: No intente modificar los parámetros de red ni crear recursos de red manualmente. Los valores correctos serán proporcionados por el instructor.

---

### Error: Parámetros de red incorrectos (IDs de VPC, subredes o IGW no válidos)

**Síntoma**: La pila de CloudFormation falla al crear recursos que dependen de la VPC o las subredes, mostrando errores como "The subnet ID does not exist", "The vpc ID does not exist" o "Value for parameter groupId is invalid".

**Causas posibles**:
1. Se ingresó un ID de VPC, subred o Internet Gateway que no existe en la región actual
2. Las subredes seleccionadas no pertenecen a la VPC indicada por el instructor
3. Se confundieron los IDs de las subredes públicas, privada y de firewall al ingresarlos en los parámetros

**Solución**:
1. Confirme con el instructor los valores exactos de los parámetros de red: VPC ID, IDs de subredes públicas, ID de subred privada, ID de subred de firewall e ID del Internet Gateway
2. Verifique que está trabajando en la región correcta (esquina superior derecha de la consola)
3. Elimine la pila fallida navegando a **CloudFormation** > **Pilas**, seleccionando la pila y haciendo clic en **Eliminar**
4. Vuelva a crear la pila con los valores correctos proporcionados por el instructor

⚠️ **Importante**: Los IDs de la infraestructura de red son recursos compartidos proporcionados por el instructor. No intente crear su propia VPC, subredes ni Internet Gateway.

---

### Error: Aplicación no accesible vía ALB (timeout o error de conexión)

**Síntoma**: Al acceder a la URL del ALB obtenida desde los Outputs de la pila de CloudFormation, el navegador muestra un error de timeout, "Este sitio no se puede alcanzar" o "Connection refused".

**Causas posibles**:
1. La pila de CloudFormation aún está en proceso de creación y los recursos no están completamente disponibles
2. El Security Group del ALB no permite tráfico entrante en el puerto 80
3. La instancia EC2 no pasó las comprobaciones de estado y aparece como no saludable en el Target Group
4. El script de UserData no se ejecutó correctamente y Apache no está en ejecución

**Solución**:
1. Verifique que la pila de CloudFormation está en estado `CREATE_COMPLETE` en la consola de **CloudFormation**
2. Navegue a **EC2** > **Grupos de destino** (Target Groups), seleccione el grupo de destino de su pila y verifique que la instancia aparece como **healthy**
3. Si la instancia aparece como **unhealthy**, espere unos minutos adicionales para que las comprobaciones de estado se completen

⏱️ **Nota**: La pila puede tardar entre 15 y 20 minutos en completarse. La instancia EC2 necesita tiempo adicional para ejecutar el script de UserData e iniciar Apache. Si después de 25 minutos la aplicación sigue sin responder, notifique al instructor.

---

### Error: Ataques SQLi/XSS no funcionan (la aplicación no muestra resultados alterados)

**Síntoma**: Al ingresar los payloads de ataque (`admin' OR '1'='1` para SQLi o `<script>alert('Tu sesión ha sido secuestrada')</script>` para XSS) en el formulario de búsqueda, la aplicación no muestra resultados alterados ni ejecuta el script en el navegador.

**Causas posibles**:
1. El script de UserData no se ejecutó correctamente durante el arranque de la instancia EC2
2. La base de datos RDS aún no está disponible y la aplicación no puede conectarse a ella
3. La tabla `employees` no fue creada durante la inicialización de la aplicación

**Solución**:
1. Verifique que la base de datos RDS está en estado **Disponible** navegando a **RDS** > **Bases de datos**
2. Si la base de datos aún está en estado **Creando**, espere a que finalice antes de reintentar los ataques
3. Si la base de datos está disponible pero los ataques no funcionan, verifique los logs de UserData conectándose a la instancia vía SSM Session Manager y revisando el archivo `/var/log/cloud-init-output.log`
4. Si el problema persiste, notifique al instructor

⏱️ **Nota**: La base de datos RDS puede tardar entre 10 y 15 minutos en estar completamente disponible después de que la pila alcance el estado `CREATE_COMPLETE`.

---

### Error: Error al configurar reglas WAF (WebACL no encontrado o permisos insuficientes)

**Síntoma**: Al navegar a la consola de AWS WAF para agregar las reglas administradas, no se encuentra el WebACL `waf-webacl-{nombre-participante}` o aparece un error de permisos al intentar modificarlo.

**Causas posibles**:
1. El WebACL no fue creado porque la pila de CloudFormation no completó exitosamente
2. Está buscando el WebACL en la región incorrecta
3. No está utilizando el nombre correcto del WebACL (debe incluir su sufijo `{nombre-participante}`)
4. Su usuario no tiene permisos suficientes para modificar recursos de AWS WAF

**Solución**:
1. Verifique que la pila de CloudFormation está en estado `CREATE_COMPLETE`
2. Confirme que está en la región correcta (esquina superior derecha de la consola)
3. Navegue a **AWS WAF** > **Web ACLs** y busque el WebACL que contenga su sufijo `{nombre-participante}`
4. Asegúrese de seleccionar la pestaña **Regional** (no CloudFront) al buscar el WebACL
5. Si recibe un error de permisos, notifique al instructor de inmediato

⚠️ **Importante**: No modifique WebACLs que no contengan su sufijo `{nombre-participante}`. Estos pueden pertenecer a otros participantes.

---

### Error: SSM Session Manager no conecta (error al iniciar sesión o timeout)

**Síntoma**: Al intentar conectarse a la instancia EC2 `ec2-webinstance-{nombre-participante}` mediante SSM Session Manager, aparece un error "Unable to start session", "TargetNotConnected" o la conexión no se establece después de varios segundos.

**Causas posibles**:
1. El rol IAM con permisos de SSM Session Manager no está correctamente adjunto a la instancia EC2
2. La instancia EC2 se encuentra en una subred sin conectividad a Internet (necesaria para comunicarse con el servicio de SSM)
3. El agente de SSM no se instaló o no se inició correctamente en la instancia
4. La instancia EC2 no está en estado **En ejecución**

**Solución**:
1. Verifique que la instancia EC2 está en estado **En ejecución** navegando a **EC2** > **Instancias**
2. Navegue a **Systems Manager** > **Session Manager** y haga clic en **Iniciar sesión**
3. Busque la instancia `ec2-webinstance-{nombre-participante}` en la lista de instancias disponibles
4. Si la instancia no aparece en la lista, espere unos minutos para que el agente de SSM se registre
5. Si después de 5 minutos la instancia sigue sin aparecer, notifique al instructor

⏱️ **Nota**: El agente de SSM puede tardar entre 2 y 5 minutos en registrarse después de que la instancia EC2 esté en ejecución. Sea paciente antes de reportar un problema.

---

### Error: Fallo en eliminación de pila (estado `DELETE_FAILED`)

**Síntoma**: Al intentar eliminar la pila `cfn-infra-segura-{nombre-participante}`, el estado cambia a `DELETE_FAILED` en lugar de `DELETE_COMPLETE`.

**Causas posibles**:
1. No se revirtieron los cambios manuales realizados durante el laboratorio (reglas agregadas al WebACL de WAF o al grupo de reglas stateful del Network Firewall)
2. Existen dependencias externas que impiden la eliminación de algún recurso de la pila
3. Un recurso fue modificado manualmente fuera de CloudFormation y no puede ser eliminado automáticamente

**Solución**:
1. Verifique que revirtió todos los cambios manuales antes de eliminar la pila:
   - Navegue a **AWS WAF** > **Web ACLs**, seleccione su WebACL y elimine las reglas administradas que agregó
   - Navegue a **VPC** > **Network Firewall** > **Grupos de reglas**, seleccione su grupo de reglas stateful y elimine las reglas que agregó
2. Navegue a **CloudFormation** > **Pilas**, seleccione la pila fallida y revise la pestaña **Eventos** para identificar el recurso que causó el fallo
3. Reintente la eliminación haciendo clic en **Eliminar** nuevamente
4. Si la eliminación sigue fallando, notifique al instructor proporcionando el mensaje de error exacto

⚠️ **Importante**: Es fundamental revertir los cambios manuales (reglas de WAF y Network Firewall) antes de eliminar la pila. De lo contrario, CloudFormation no podrá eliminar los recursos correctamente.

---

## Errores Generales

### Error: Errores de permisos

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

**Síntoma**: Aparece un mensaje indicando que se ha alcanzado el límite de un recurso, como "LimitExceeded" o "Maximum number of policies/users/roles reached".

**Causas posibles**:
1. La cuenta compartida ha alcanzado el límite de recursos IAM permitidos
2. Múltiples participantes han creado recursos que en conjunto exceden la cuota de la cuenta

**Solución**:
1. No intente solucionar este error por su cuenta
2. Notifique al instructor de inmediato indicando:
   - El tipo de recurso que intentaba crear (política, usuario, rol, analizador)
   - El mensaje de error exacto
3. El instructor puede solicitar un aumento de cuota o liberar recursos no utilizados

⚠️ **Importante**: Los errores de cuotas requieren intervención del instructor. No elimine recursos de otros participantes para liberar espacio.

---

### Error: Región incorrecta

**Síntoma**: No encuentra los recursos creados previamente, o los recursos del instructor no aparecen en la consola. Los servicios muestran listas vacías cuando deberían tener recursos.

**Causas posibles**:
1. Cambió de región accidentalmente durante el laboratorio
2. No verificó la región al inicio del laboratorio (Paso 0)
3. Abrió una nueva pestaña del navegador que cargó una región diferente

**Solución**:
1. Verifique la región actual en la esquina superior derecha de la consola de AWS
2. Confirme con el instructor cuál es la región correcta para el laboratorio
3. Haga clic en el selector de región y seleccione la región indicada
4. Actualice la página (F5) para ver los recursos de la región correcta
5. Si creó recursos en la región incorrecta, deberá eliminarlos manualmente en esa región y recrearlos en la región correcta
