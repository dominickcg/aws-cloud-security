# 🔒 Laboratorio 1.1: Gestión de Identidad y Acceso con AWS IAM

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Crear Política con Permisos Excesivos](#paso-1-crear-política-con-permisos-excesivos)
- [Paso 2: Crear Usuario IAM](#paso-2-crear-usuario-iam)
- [Verificación 1](#verificación-1)
- [Paso 3: Crear Rol con Trust Policy](#paso-3-crear-rol-con-trust-policy)
- [Paso 4: Adjuntar Política al Rol](#paso-4-adjuntar-política-al-rol)
- [Verificación 2](#verificación-2)
- [Paso 5: Validar Permisos con IAM Policy Simulator](#paso-5-validar-permisos-con-iam-policy-simulator)
- [Verificación 3](#verificación-3)
- [Paso 6: Configurar IAM Access Analyzer](#paso-6-configurar-iam-access-analyzer)
- [Paso 7: Revisar Hallazgos de Acceso No Utilizado](#paso-7-revisar-hallazgos-de-acceso-no-utilizado)
- [Paso 8: Remediar Política Aplicando Privilegio Mínimo](#paso-8-remediar-política-aplicando-privilegio-mínimo)
- [Verificación 4](#verificación-4)
- [Paso 9: Verificar Resolución de Hallazgos](#paso-9-verificar-resolución-de-hallazgos)
- [Paso 10: Limpieza de Recursos](#paso-10-limpieza-de-recursos)
- [Verificación Final](#verificación-final)
- [Solución de Problemas](#solución-de-problemas)
- [Limpieza del Día](#limpieza-del-día)

## Tiempo Estimado

~45 minutos

## Objetivos de Aprendizaje

Al completar este laboratorio, usted será capaz de:

- Crear políticas IAM administradas por el cliente y comprender cómo los permisos excesivos generan deuda técnica de seguridad
- Configurar la delegación de accesos mediante Trust Policy y la acción `sts:AssumeRole`, diferenciando entre autenticación y autorización
- Utilizar IAM Policy Simulator para validar la superficie de ataque de un rol antes de que los permisos sean explotados
- Aplicar el Principio de Privilegio Mínimo utilizando IAM Access Analyzer (Unused Access) para detectar y remediar permisos no utilizados

## Prerrequisitos

Antes de comenzar este laboratorio, asegúrese de contar con lo siguiente:

- Acceso a la consola de AWS con las credenciales proporcionadas por el instructor
- Región de AWS correcta configurada (será indicada por el instructor)
- Su identificador de participante (`{nombre-participante}`) que utilizará como sufijo en todos los recursos que cree durante el laboratorio


## Paso 0: Verificación de Región

Antes de crear cualquier recurso, es fundamental confirmar que está trabajando en la región de AWS correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. Crear recursos en la región incorrecta puede generar confusión y dificultar la limpieza posterior.

## Paso 1: Crear Política con Permisos Excesivos

En este paso, creará una política IAM administrada por el cliente con permisos intencionalmente excesivos. Esta política representa un escenario común de deuda técnica de seguridad que remediará más adelante en el laboratorio.

1. Utilice la barra de búsqueda global (parte superior) y escriba `IAM`. Haga clic en el servicio **IAM** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Políticas**

3. Haga clic en el botón **Crear política**

4. En la página de creación de política, seleccione la pestaña **JSON** para cambiar al editor JSON

5. Elimine el contenido predeterminado del editor y copie el contenido del archivo `legacy-admin-policy.json` ubicado en esta carpeta. El contenido es el siguiente:

   ```json
   {
       "Version": "2012-10-17",
       "Statement": [
           {
               "Sid": "LegacyAdminAccess",
               "Effect": "Allow",
               "Action": [
                   "s3:*",
                   "ec2:*",
                   "iam:*"
               ],
               "Resource": "*"
           }
       ]
   }
   ```

   > Esta política otorga permisos completos sobre los servicios S3, EC2 e IAM a cualquier recurso. En un entorno de producción, esto representaría un riesgo de seguridad significativo.

6. Haga clic en el botón **Siguiente**

7. Configure los siguientes parámetros de la política:
   - **Nombre de la política**: `iam-legacy-admin-policy-{nombre-participante}`
   - **Descripción** (opcional): `Política con permisos excesivos para ejercicio de laboratorio`

8. Haga clic en el botón **Crear política**

## Paso 2: Crear Usuario IAM

Ahora creará un usuario IAM que representará a un auditor junior en la organización. Este usuario no tendrá credenciales de acceso directo; más adelante se le otorgará acceso mediante la asunción de un rol.

1. En el panel de navegación de la izquierda del servicio IAM, haga clic en **Usuarios**

2. Haga clic en el botón **Crear usuario**

3. Configure los siguientes parámetros del usuario:
   - **Nombre de usuario**: `iam-junior-auditor-{nombre-participante}`

4. En la sección **Proporcionar acceso de usuario a la consola de administración de AWS**, asegúrese de que la casilla **NO** esté marcada. Este usuario no necesita acceso a la consola

5. Haga clic en el botón **Siguiente**

6. En la página **Establecer permisos**, seleccione **Adjuntar políticas directamente** pero no adjunte ninguna política en este momento. Haga clic en **Siguiente**

7. Revise la configuración del usuario y haga clic en el botón **Crear usuario**

> No se crearán claves de acceso para este usuario. El acceso se gestionará exclusivamente mediante la asunción de un rol IAM en los pasos siguientes.

## Verificación 1

**✓ Verificación**: Confirme que los recursos creados en los Pasos 1 y 2 existen correctamente:

- En el panel de navegación de la izquierda, haga clic en **Políticas**. Utilice la barra de búsqueda y escriba `iam-legacy-admin-policy-{nombre-participante}`. Confirme que la política aparece en la lista
- En el panel de navegación de la izquierda, haga clic en **Usuarios**. Confirme que el usuario `iam-junior-auditor-{nombre-participante}` aparece en la lista

⚠️ Si alguno de los recursos no aparece, verifique que está en la región correcta y que utilizó el nombre exacto con su sufijo `{nombre-participante}`. Si el problema persiste, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 3: Crear Rol con Trust Policy

En este paso, creará un rol IAM con una política de confianza (Trust Policy) que autoriza al usuario `iam-junior-auditor-{nombre-participante}` a asumir dicho rol mediante la acción `sts:AssumeRole`. Esto establece la delegación de accesos entre identidades.

1. Utilice la barra de búsqueda global (parte superior) y escriba `IAM`. Haga clic en el servicio **IAM** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Roles**

3. Haga clic en el botón **Crear rol**

4. En la sección **Tipo de entidad de confianza**, seleccione la opción **Política de confianza personalizada** (Custom trust policy)

5. En el editor JSON de la política de confianza, elimine el contenido predeterminado y copie el contenido del archivo `trust-policy.json` ubicado en esta carpeta. El contenido es el siguiente:

   ```json
   {
       "Version": "2012-10-17",
       "Statement": [
           {
               "Sid": "AllowAssumeRole",
               "Effect": "Allow",
               "Principal": {
                   "AWS": "arn:aws:iam::ACCOUNT_ID:user/iam-junior-auditor-{nombre-participante}"
               },
               "Action": "sts:AssumeRole"
           }
       ]
   }
   ```

6. Antes de continuar, debe reemplazar los valores de marcador de posición en la Trust Policy:
   - Reemplace `ACCOUNT_ID` con el ID de la cuenta de AWS compartida (proporcionado por el instructor). Por ejemplo: `123456789012`
   - Reemplace `{nombre-participante}` con su identificador de participante

   > El ARN resultante debe tener el formato: `arn:aws:iam::123456789012:user/iam-junior-auditor-su-nombre`

7. Haga clic en el botón **Siguiente**

8. En la página **Agregar permisos**, no seleccione ninguna política en este momento. Haga clic en **Siguiente**

9. Configure los siguientes parámetros del rol:
   - **Nombre del rol**: `iam-cross-account-role-{nombre-participante}`
   - **Descripción** (opcional): `Rol con Trust Policy para ejercicio de laboratorio`

10. Haga clic en el botón **Crear rol**

## Paso 4: Adjuntar Política al Rol

Ahora adjuntará la política con permisos excesivos que creó en el Paso 1 al rol recién creado. Esto define qué acciones puede realizar el rol una vez que sea asumido.

1. En el panel de navegación de la izquierda del servicio IAM, haga clic en **Roles**

2. Utilice la barra de búsqueda y escriba `iam-cross-account-role-{nombre-participante}`. Haga clic en el nombre del rol para abrir su página de detalle

3. Navegue a la pestaña **Permisos** del rol

4. Haga clic en el menú desplegable **Agregar permisos** y seleccione **Adjuntar políticas**

5. En la barra de búsqueda de políticas, escriba `iam-legacy-admin-policy-{nombre-participante}`

6. Marque la casilla junto a la política `iam-legacy-admin-policy-{nombre-participante}` y haga clic en el botón **Agregar permisos**

> **Concepto clave: Trust Policy vs Identity-Based Policy**
>
> Es importante comprender la diferencia entre estos dos tipos de políticas que acaba de configurar:
>
> - **Trust Policy (Política de confianza)**: Define *quién* puede asumir el rol. En este laboratorio, la Trust Policy autoriza al usuario `iam-junior-auditor-{nombre-participante}` a asumir el rol mediante `sts:AssumeRole`. Es como la lista de personas autorizadas a entrar por una puerta.
>
> - **Identity-Based Policy (Política basada en identidad)**: Define *qué puede hacer* el rol una vez asumido. En este caso, la política `iam-legacy-admin-policy-{nombre-participante}` otorga permisos sobre S3, EC2 e IAM. Es como las llaves que determinan a qué habitaciones puede acceder una vez dentro.
>
> En resumen: la Trust Policy controla la **autenticación** (quién puede asumir el rol) y la Identity-Based Policy controla la **autorización** (qué acciones puede realizar).

## Verificación 2

**✓ Verificación**: Confirme que el rol y sus políticas están configurados correctamente:

- En el panel de navegación de la izquierda, haga clic en **Roles**. Utilice la barra de búsqueda y escriba `iam-cross-account-role-{nombre-participante}`. Confirme que el rol aparece en la lista
- Haga clic en el nombre del rol para abrir su detalle. En la pestaña **Relaciones de confianza**, confirme que el campo **Entidades de confianza** muestra el ARN del usuario `iam-junior-auditor-{nombre-participante}`
- En la pestaña **Permisos**, confirme que la política `iam-legacy-admin-policy-{nombre-participante}` aparece adjunta al rol

⚠️ Si el rol no aparece o la Trust Policy no muestra el principal correcto, verifique que reemplazó correctamente el `ACCOUNT_ID` y el `{nombre-participante}` en el Paso 3. Si el problema persiste, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 5: Validar Permisos con IAM Policy Simulator

Ahora utilizará IAM Policy Simulator para evaluar los permisos del rol y confirmar que la política excesiva representa un riesgo real de seguridad. Policy Simulator permite probar el efecto de las políticas sin ejecutar acciones reales sobre los recursos de AWS.

1. Desde la consola de IAM, en el panel de navegación de la izquierda, haga clic en **Roles**

2. Utilice la barra de búsqueda y escriba `iam-cross-account-role-{nombre-participante}`. Haga clic en el nombre del rol para abrir su página de detalle

3. En la pestaña **Permisos** del rol, verifique que la política `iam-legacy-admin-policy-{nombre-participante}` aparece en la lista de políticas adjuntas

4. Abra IAM Policy Simulator. Para ello, en el panel de navegación de la izquierda de la consola de IAM, desplácese hacia abajo y haga clic en **Policy Simulator** (se abrirá en una nueva pestaña del navegador)

   > IAM Policy Simulator es una herramienta que evalúa lógicamente las políticas IAM y determina si una acción específica sería permitida o denegada, sin necesidad de ejecutar la acción real. Es fundamental para auditar permisos antes de que sean explotados.

5. En el panel izquierdo de Policy Simulator, expanda la sección **Roles** y seleccione el rol `iam-cross-account-role-{nombre-participante}`

6. Verifique que en el panel central aparece la política `iam-legacy-admin-policy-{nombre-participante}` cargada para evaluación

7. Simule la acción `ec2:TerminateInstances`:
   - En el menú desplegable **Servicio**, seleccione **EC2**
   - En el menú desplegable **Acción**, seleccione `TerminateInstances`
   - Haga clic en el botón **Ejecutar simulación** (Run Simulation)
   - **Resultado esperado**: La columna de resultado debe mostrar **allowed** (permitido). Esto confirma que el rol tiene permisos para terminar instancias EC2, lo cual representa una vulnerabilidad de seguridad

8. Simule la acción `iam:DeleteUser`:
   - En el menú desplegable **Servicio**, seleccione **IAM**
   - En el menú desplegable **Acción**, seleccione `DeleteUser`
   - Haga clic en el botón **Ejecutar simulación** (Run Simulation)
   - **Resultado esperado**: La columna de resultado debe mostrar **allowed** (permitido). Esto confirma que el rol podría eliminar usuarios IAM, un permiso extremadamente peligroso en un entorno compartido

9. Simule la acción `rds:DeleteDBInstance`:
   - En el menú desplegable **Servicio**, seleccione **RDS**
   - En el menú desplegable **Acción**, seleccione `DeleteDBInstance`
   - Haga clic en el botón **Ejecutar simulación** (Run Simulation)
   - **Resultado esperado**: La columna de resultado debe mostrar **implicitDeny** (denegado implícitamente). Esto ocurre porque la política `iam-legacy-admin-policy-{nombre-participante}` solo incluye permisos para S3, EC2 e IAM; cualquier acción fuera de estos servicios es denegada implícitamente al no estar incluida en ninguna declaración de permiso

   > **Denegación implícita**: En AWS IAM, toda acción que no esté explícitamente permitida por una política es denegada de forma predeterminada. Esto se conoce como denegación implícita y es un principio fundamental del modelo de seguridad de AWS. A diferencia de una denegación explícita (con `"Effect": "Deny"`), la denegación implícita simplemente significa que no existe ninguna política que otorgue el permiso solicitado.

> **Implicaciones de seguridad**: Los resultados de esta simulación confirman que el rol `iam-cross-account-role-{nombre-participante}` tiene permisos peligrosos que podrían ser explotados. Un atacante que logre asumir este rol podría terminar instancias EC2 críticas o eliminar usuarios IAM, comprometiendo la disponibilidad y la integridad del entorno. Estos permisos excesivos violan el Principio de Privilegio Mínimo y serán remediados en los pasos siguientes utilizando IAM Access Analyzer.

## Verificación 3

**✓ Verificación**: Confirme los resultados de la simulación en IAM Policy Simulator:

- `ec2:TerminateInstances` → **allowed** (vulnerabilidad confirmada: el rol puede terminar instancias EC2)
- `iam:DeleteUser` → **allowed** (vulnerabilidad confirmada: el rol puede eliminar usuarios IAM)
- `rds:DeleteDBInstance` → **implicitDeny** (denegación implícita funcionando correctamente: la acción no está incluida en la política)

Estos resultados demuestran que la política `iam-legacy-admin-policy-{nombre-participante}` otorga permisos excesivos sobre EC2 e IAM que representan un riesgo de seguridad real. La denegación implícita de RDS confirma que el modelo de seguridad de AWS funciona correctamente para servicios no incluidos en la política.

⚠️ Si los resultados de la simulación no coinciden con los esperados, verifique que seleccionó el rol correcto `iam-cross-account-role-{nombre-participante}` y que la política `iam-legacy-admin-policy-{nombre-participante}` aparece cargada en el simulador. Si el problema persiste, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 6: Configurar IAM Access Analyzer

Ahora configurará IAM Access Analyzer con la característica de análisis de acceso no utilizado (Unused Access). Esta herramienta utiliza razonamiento automatizado para identificar permisos concedidos que no han sido utilizados, permitiéndole aplicar el Principio de Privilegio Mínimo de forma práctica.

1. Desde la consola de IAM, en el panel de navegación de la izquierda, desplácese hacia abajo y en la sección **Access Analyzer**, haga clic en **Configuración del analizador** (Analyzer settings)

2. En la página de configuración del analizador, haga clic en el botón **Crear analizador**

3. En la sección **Analysis**, seleccione **Principal analysis - Unused access** (Análisis de acceso no utilizado)

4. Configure los siguientes parámetros del analizador:
   - **Nombre del analizador**: `iam-unused-access-analyzer-{nombre-participante}`
   - Mantenga las demás opciones con sus valores predeterminados

5. Haga clic en el botón **Crear analizador**

⏱️ **Nota**: El análisis de acceso no utilizado puede tardar varios minutos en completarse. IAM Access Analyzer necesita evaluar el historial de uso de permisos de las entidades en su cuenta. Mientras espera, puede revisar la documentación del analizador en la misma página.

> **Concepto clave: IAM Access Analyzer (Unused Access)**
>
> IAM Access Analyzer con la característica Unused Access examina los permisos otorgados a roles y usuarios IAM y los compara con la actividad real registrada en AWS CloudTrail. Si un permiso fue concedido pero nunca utilizado durante el periodo de análisis, el analizador genera un hallazgo indicando que ese permiso es candidato a ser eliminado. Esto permite implementar el Principio de Privilegio Mínimo de forma basada en evidencia, no en suposiciones.

## Paso 7: Revisar Hallazgos de Acceso No Utilizado

Una vez que el análisis haya finalizado, revisará los hallazgos generados por IAM Access Analyzer para identificar los permisos no utilizados asociados al rol que creó anteriormente.

1. Desde la consola de IAM, en el panel de navegación de la izquierda, en la sección **Access Analyzer**, haga clic en **Hallazgos** (Findings) del analizador de acceso no utilizado

2. En la lista de hallazgos, busque las entradas asociadas al rol `iam-cross-account-role-{nombre-participante}`. Debería observar hallazgos que indican acciones no utilizadas

3. Identifique los hallazgos que señalan las siguientes acciones no utilizadas:
   - `ec2:*` — Permisos completos de EC2 que fueron concedidos pero nunca utilizados por el rol
   - `iam:*` — Permisos completos de IAM que fueron concedidos pero nunca utilizados por el rol

4. Haga clic en uno de los hallazgos para ver su detalle. Observe la información proporcionada:
   - **Recurso afectado**: El rol `iam-cross-account-role-{nombre-participante}`
   - **Acciones no utilizadas**: Las acciones específicas que nunca fueron ejecutadas
   - **Recomendación**: Eliminar los permisos no utilizados para cumplir con el Principio de Privilegio Mínimo

> Estos hallazgos confirman lo que la simulación del Paso 5 ya sugería: el rol tiene permisos sobre EC2 e IAM que nunca ha necesitado. La diferencia es que IAM Access Analyzer proporciona evidencia basada en el uso real, no solo en una evaluación lógica. Esto le permite tomar decisiones de remediación fundamentadas en datos.

## Paso 8: Remediar Política Aplicando Privilegio Mínimo

Ahora remediará la política excesiva eliminando las acciones no utilizadas (`ec2:*` e `iam:*`) y conservando únicamente los permisos de S3. Esto aplica el Principio de Privilegio Mínimo basándose en los hallazgos de IAM Access Analyzer.

1. Desde la consola de IAM, en el panel de navegación de la izquierda, haga clic en **Políticas**

2. Utilice la barra de búsqueda y escriba `iam-legacy-admin-policy-{nombre-participante}`. Haga clic en el nombre de la política para abrir su página de detalle

3. En la pestaña **Permisos** de la política, haga clic en el botón **Editar**

4. En el editor de políticas, seleccione la pestaña **JSON** si no está ya seleccionada

5. Elimine todo el contenido actual del editor y reemplácelo con el contenido del archivo `remediated-s3-only-policy.json` ubicado en esta carpeta. El contenido es el siguiente:

   ```json
   {
       "Version": "2012-10-17",
       "Statement": [
           {
               "Sid": "RemediatedS3OnlyAccess",
               "Effect": "Allow",
               "Action": [
                   "s3:*"
               ],
               "Resource": "*"
           }
       ]
   }
   ```

   > Observe los cambios clave en la política remediada:
   > - Se eliminaron las acciones `ec2:*` e `iam:*` que IAM Access Analyzer identificó como no utilizadas
   > - Se conservó únicamente `s3:*`, que es el único servicio que el rol necesita
   > - Se actualizó el `Sid` de `LegacyAdminAccess` a `RemediatedS3OnlyAccess` para reflejar la remediación aplicada

6. Haga clic en el botón **Siguiente**

7. Revise los cambios en la página de revisión y haga clic en el botón **Guardar cambios**

> **Principio de Privilegio Mínimo aplicado**: Con esta remediación, el rol `iam-cross-account-role-{nombre-participante}` ya no puede ejecutar acciones como `ec2:TerminateInstances` ni `iam:DeleteUser` que representaban vulnerabilidades de seguridad confirmadas en el Paso 5. El rol ahora solo tiene los permisos estrictamente necesarios para operar con S3.

## Verificación 4

**✓ Verificación**: Confirme que la remediación de la política se aplicó correctamente:

- En el panel de navegación de la izquierda, haga clic en **Políticas**. Utilice la barra de búsqueda y escriba `iam-legacy-admin-policy-{nombre-participante}`. Haga clic en la política y verifique que en la pestaña **Permisos** solo aparece la acción `s3:*` (las acciones `ec2:*` e `iam:*` ya no deben estar presentes)
- Navegue a **Access Analyzer** en el panel de navegación de la izquierda. Verifique que los hallazgos asociados al rol `iam-cross-account-role-{nombre-participante}` se muestran como resueltos o están en proceso de resolución (el analizador puede tardar unos minutos en reflejar los cambios)

⚠️ Si la política aún muestra las acciones `ec2:*` o `iam:*`, verifique que guardó los cambios correctamente en el Paso 8. Si los hallazgos de Access Analyzer no se actualizan después de varios minutos, esto es normal; el analizador actualiza los hallazgos periódicamente. Si el problema persiste, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 9: Verificar Resolución de Hallazgos

Antes de proceder con la limpieza, verificará que los hallazgos de IAM Access Analyzer se han actualizado para reflejar la remediación aplicada en el Paso 8.

1. Desde la consola de IAM, en el panel de navegación de la izquierda, en la sección **Access Analyzer**, haga clic en **Hallazgos** (Findings) del analizador de acceso no utilizado

2. En la lista de hallazgos, busque las entradas asociadas al rol `iam-cross-account-role-{nombre-participante}`. Verifique que los hallazgos relacionados con las acciones `ec2:*` e `iam:*` se muestran con estado **Resuelto** (Resolved) o están en proceso de resolución

> Después de modificar la política en el Paso 8, IAM Access Analyzer detecta que las acciones previamente reportadas como no utilizadas (`ec2:*` e `iam:*`) ya no están presentes en la política. Esto hace que los hallazgos correspondientes se marquen como resueltos. El tiempo que tarda el analizador en reflejar estos cambios puede variar; si los hallazgos aún aparecen como activos, espere unos minutos y actualice la página.

## Paso 10: Limpieza de Recursos

Ahora eliminará de forma ordenada todos los recursos que creó durante este laboratorio. Es fundamental seguir el orden exacto de eliminación para evitar errores de dependencia.

⚠️ **IMPORTANTE**: Elimine ÚNICAMENTE los recursos que contengan su sufijo `{nombre-participante}`. NUNCA modifique ni elimine recursos que no incluyan su sufijo. Los recursos creados por otros participantes o por el instructor son recursos compartidos — "Recurso compartido - NO modificar".

**Orden de eliminación:**

1. **Desvincular la política del rol**:
   - Desde la consola de IAM, en el panel de navegación de la izquierda, haga clic en **Roles**
   - Utilice la barra de búsqueda y escriba `iam-cross-account-role-{nombre-participante}`. Haga clic en el nombre del rol para abrir su página de detalle
   - En la pestaña **Permisos**, localice la política `iam-legacy-admin-policy-{nombre-participante}`
   - Haga clic en el botón **Eliminar** (o **Desvincular**) junto a la política `iam-legacy-admin-policy-{nombre-participante}` para desvincularla del rol
   - Confirme la acción cuando se le solicite

2. **Eliminar el rol**:
   - En el panel de navegación de la izquierda, haga clic en **Roles**
   - Utilice la barra de búsqueda y escriba `iam-cross-account-role-{nombre-participante}`
   - Seleccione el rol marcando la casilla junto a su nombre
   - Haga clic en el botón **Eliminar**
   - Escriba el nombre del rol `iam-cross-account-role-{nombre-participante}` para confirmar la eliminación y haga clic en **Eliminar**

3. **Eliminar el usuario**:
   - En el panel de navegación de la izquierda, haga clic en **Usuarios**
   - Utilice la barra de búsqueda y escriba `iam-junior-auditor-{nombre-participante}`
   - Seleccione el usuario marcando la casilla junto a su nombre
   - Haga clic en el botón **Eliminar**
   - Escriba el nombre del usuario `iam-junior-auditor-{nombre-participante}` para confirmar la eliminación y haga clic en **Eliminar**

4. **Eliminar la política**:
   - En el panel de navegación de la izquierda, haga clic en **Políticas**
   - Utilice la barra de búsqueda y escriba `iam-legacy-admin-policy-{nombre-participante}`
   - Haga clic en el nombre de la política para abrir su página de detalle
   - Haga clic en el botón **Eliminar** (o en el menú **Acciones** y seleccione **Eliminar**)
   - Confirme la eliminación cuando se le solicite

5. **Eliminar el analizador de Access Analyzer**:
   - En el panel de navegación de la izquierda, haga clic en **Access Analyzer**
   - En la lista de analizadores, localice `iam-unused-access-analyzer-{nombre-participante}`
   - Seleccione el analizador y haga clic en el botón **Eliminar**
   - Confirme la eliminación cuando se le solicite

⚠️ Si recibe un error al intentar eliminar algún recurso (por ejemplo, "Cannot delete entity, must detach all policies first"), verifique que completó los pasos anteriores en el orden indicado. Si el problema persiste, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Verificación Final

**✓ Verificación**: Confirme que TODOS los recursos creados durante este laboratorio han sido eliminados correctamente:

- En el panel de navegación de la izquierda, haga clic en **Políticas**. Utilice la barra de búsqueda y escriba `iam-legacy-admin-policy-{nombre-participante}`. Confirme que la política ya NO aparece en la lista
- En el panel de navegación de la izquierda, haga clic en **Roles**. Utilice la barra de búsqueda y escriba `iam-cross-account-role-{nombre-participante}`. Confirme que el rol ya NO aparece en la lista
- En el panel de navegación de la izquierda, haga clic en **Usuarios**. Utilice la barra de búsqueda y escriba `iam-junior-auditor-{nombre-participante}`. Confirme que el usuario ya NO aparece en la lista
- En el panel de navegación de la izquierda, haga clic en **Access Analyzer**. Confirme que el analizador `iam-unused-access-analyzer-{nombre-participante}` ya NO aparece en la lista

⚠️ Si alguno de los recursos aún aparece en la consola, repita el paso de eliminación correspondiente. Si no puede eliminar un recurso, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Solución de Problemas

Si encuentra dificultades durante este laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM
- Errores de límites de cuota de AWS

## Limpieza del Día

Al finalizar todas las actividades del día, puede consultar las [instrucciones de limpieza opcionales](../limpieza/README.md) para eliminar recursos que no serán necesarios en sesiones posteriores.

> **Nota**: La limpieza del día es opcional. Solo realícela si el instructor lo indica o si no continuará con laboratorios posteriores que dependan de los recursos creados.
