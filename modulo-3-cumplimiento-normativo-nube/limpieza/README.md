# 🧹 Limpieza de Recursos — Módulo 3

**Nota**: Realice esta limpieza al finalizar el laboratorio o cuando el instructor lo indique.

⚠️ **CRÍTICO**: El AWS Config Recorder (habilitado por el instructor) NO debe ser deshabilitado por los participantes. Este es un recurso compartido esencial para el funcionamiento de la cuenta.

⚠️ **IMPORTANTE**: Elimine ÚNICAMENTE los recursos que contengan su sufijo `{nombre-participante}`. NUNCA modifique ni elimine recursos que no incluyan su sufijo.

⚠️ **IMPORTANTE**: NO modifique ni elimine recursos compartidos. Los recursos creados por otros participantes o por el instructor son recursos compartidos — "Recurso compartido - NO modificar".

---

## Paso 1: Revertir Cambios Manuales

Antes de eliminar la pila de CloudFormation, es necesario revertir todos los cambios manuales realizados durante el laboratorio. Si no se revierten estos cambios, la eliminación de la pila puede fallar o pueden quedar recursos huérfanos en la cuenta.

### 1a. Deshabilitar reglas de AWS Config creadas por el participante

Durante la Parte 1 del laboratorio, se crearon 3 reglas managed de AWS Config. Estas reglas deben eliminarse antes de proceder con la eliminación de la pila.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Config`. Haga clic en el servicio **AWS Config** en los resultados
2. En el panel de navegación de la izquierda, haga clic en **Reglas** (Rules)
3. Localice las siguientes reglas creadas durante el laboratorio:
   - `s3-default-encryption-kms`
   - `s3-bucket-level-public-access-prohibited`
   - `iam-user-mfa-enabled`
4. Seleccione la primera regla `s3-default-encryption-kms` marcando la casilla junto a su nombre
5. Haga clic en el botón **Eliminar** (Delete) y confirme la eliminación escribiendo `Eliminar` en el campo de confirmación
6. Repita los pasos 4 y 5 para la regla `s3-bucket-level-public-access-prohibited`
7. Repita los pasos 4 y 5 para la regla `iam-user-mfa-enabled`

**✓ Verificación**: En la lista de reglas de AWS Config, confirme que las 3 reglas creadas durante el laboratorio ya no aparecen.

> **Nota**: Si alguna regla fue creada por otro participante o por el instructor, NO la elimine. Solo elimine las reglas que usted creó durante el laboratorio.

### 1b. Eliminar evaluación de AWS Audit Manager

Durante la Parte 2 del laboratorio, se creó una evaluación en AWS Audit Manager. Esta evaluación debe eliminarse manualmente.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Audit Manager`. Haga clic en el servicio **AWS Audit Manager** en los resultados
2. En el panel de navegación de la izquierda, haga clic en **Evaluaciones** (Assessments)
3. Localice la evaluación `evaluacion-cumplimiento-{nombre-participante}` en la lista
4. Haga clic en el nombre de la evaluación para abrir su página de detalle
5. En la esquina superior derecha, haga clic en **Cambiar estado** (Change status) y seleccione **Inactiva** (Inactive)
6. Confirme el cambio de estado
7. Regrese a la lista de evaluaciones haciendo clic en **Evaluaciones** en el panel de navegación
8. Seleccione la evaluación `evaluacion-cumplimiento-{nombre-participante}`
9. Haga clic en **Eliminar** (Delete) y confirme la eliminación

**✓ Verificación**: En la lista de evaluaciones de Audit Manager, confirme que la evaluación `evaluacion-cumplimiento-{nombre-participante}` ya no aparece.

### 1c. Deshabilitar estándar de Security Hub

Durante la Parte 2 del laboratorio, se habilitó el estándar "AWS Foundational Security Best Practices" en Security Hub. Este estándar debe deshabilitarse.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Security Hub`. Haga clic en el servicio **Security Hub** en los resultados
2. En el panel de navegación de la izquierda, haga clic en **Estándares de seguridad** (Security standards)
3. Localice el estándar **AWS Foundational Security Best Practices v1.0.0**
4. Haga clic en **Deshabilitar** (Disable) junto al estándar
5. Confirme la deshabilitación cuando se le solicite

**✓ Verificación**: En la lista de estándares de seguridad, confirme que el estándar "AWS Foundational Security Best Practices" muestra el estado **Deshabilitado** (Disabled).

> **Nota**: Si otros estándares fueron habilitados por el instructor o por otros participantes, NO los deshabilite. Solo deshabilite el estándar que usted habilitó durante el laboratorio.

---

## Paso 2: Eliminar Pila de CloudFormation

Una vez revertidos todos los cambios manuales, proceda a eliminar la pila de CloudFormation:

1. Utilice la barra de búsqueda global (parte superior) y escriba `CloudFormation`. Haga clic en el servicio **CloudFormation** en los resultados
2. En el panel de navegación de la izquierda, haga clic en **Pilas** (Stacks)
3. Localice la pila `cfn-cumplimiento-{nombre-participante}` en la lista
4. Seleccione la pila marcando el botón de radio junto a su nombre
5. Haga clic en el botón **Eliminar** (Delete)
6. Confirme la eliminación cuando se le solicite

⏱️ **Nota**: La eliminación de la pila puede tardar 5-10 minutos. La pila eliminará automáticamente todos los recursos que desplegó (buckets S3, usuario IAM, CloudTrail trail).

⚠️ **Si la eliminación falla** (estado `DELETE_FAILED`): Es probable que el bucket de CloudTrail contenga archivos de log. En ese caso:

1. Navegue a **S3** en la consola de AWS
2. Localice el bucket `trail-cumplimiento-{nombre-participante}-{account-id}`
3. Haga clic en el nombre del bucket para abrirlo
4. Seleccione todos los objetos y haga clic en **Eliminar** (Delete)
5. Confirme la eliminación escribiendo `eliminar permanentemente` en el campo de confirmación
6. Regrese a **CloudFormation** > **Pilas**
7. Seleccione la pila fallida y haga clic en **Eliminar** (Delete) nuevamente

⚠️ **IMPORTANTE**: Elimine ÚNICAMENTE la pila que contenga su sufijo `{nombre-participante}`. Las pilas de otros participantes son recursos compartidos — "Recurso compartido - NO modificar".

---

## Paso 3: Verificación Final

**✓ Verificación**: Confirme que no quedan recursos con su sufijo `{nombre-participante}` en las siguientes consolas:

- **S3**: Navegue a **S3** > **Buckets**. Busque `{nombre-participante}`. Confirme que no aparecen buckets con su sufijo (datos-personales, documentos-entidad, trail-cumplimiento)
- **IAM**: Navegue a **IAM** > **Usuarios**. Busque `{nombre-participante}`. Confirme que no aparece el usuario `auditor-{nombre-participante}`
- **CloudTrail**: Navegue a **CloudTrail** > **Trails**. Confirme que no aparece el trail `trail-cumplimiento-{nombre-participante}`
- **CloudFormation**: Navegue a **CloudFormation** > **Pilas**. Confirme que no aparecen pilas activas con su sufijo `{nombre-participante}`

> **Nota**: El AWS Config Recorder, los servicios de seguridad compartidos (Security Hub base, Audit Manager base) y cualquier recurso sin su sufijo son infraestructura compartida desplegada por el instructor. Estos recursos NO deben ser verificados ni eliminados por los participantes.

⚠️ Si no puede eliminar algún recurso, notifique al instructor de inmediato. No intente solucionar este error por su cuenta. Consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) para más información.
