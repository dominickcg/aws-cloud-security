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
