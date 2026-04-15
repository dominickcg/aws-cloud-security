# 🧹 Limpieza de Recursos - Gestión de Riesgos en la Nube

**Nota**: Realice esta limpieza al finalizar el laboratorio o cuando el instructor lo indique.

⚠️ **IMPORTANTE**: Elimine ÚNICAMENTE los recursos que contengan su sufijo `{nombre-participante}`. NUNCA modifique ni elimine recursos que no incluyan su sufijo. Los recursos creados por otros participantes o por el instructor son recursos compartidos — "Recurso compartido - NO modificar".

> **Nota**: La infraestructura de red preexistente (VPC, subredes, Internet Gateway, NAT Gateway) y los servicios de seguridad compartidos (AWS Config, Amazon Inspector, Amazon Macie, AWS Security Hub, Amazon GuardDuty) fueron desplegados por el instructor. Estos recursos NO deben ser eliminados por los participantes.

---

## Paso 1: Revertir Cambios Manuales

Antes de eliminar la pila de CloudFormation, es necesario revertir todos los cambios manuales realizados durante el laboratorio. Si no se revierten estos cambios, la eliminación de la pila puede fallar.

### 1.1 Eliminar el secreto de AWS Secrets Manager

1. Utilice la barra de búsqueda global (parte superior) y escriba `Secrets Manager`. Haga clic en el servicio **Secrets Manager** en los resultados
2. En el panel de navegación de la izquierda, haga clic en **Secretos** (Secrets)
3. Busque el secreto `secreto-rds-{nombre-participante}` en la lista
4. Seleccione el secreto y haga clic en **Acciones** > **Eliminar secreto** (Delete secret)
5. Configure el período de espera mínimo (7 días) y confirme la eliminación

### 1.2 Desasociar y eliminar la Web ACL de AWS WAF

1. Utilice la barra de búsqueda global (parte superior) y escriba `WAF`. Haga clic en el servicio **WAF & Shield** en los resultados
2. En el panel de navegación de la izquierda, haga clic en **Web ACLs**
3. Asegúrese de que la región seleccionada sea la correcta (la misma utilizada durante el laboratorio)
4. Haga clic en el nombre de la Web ACL `waf-tribunal-{nombre-participante}` para abrir su página de detalle
5. Haga clic en la pestaña **Recursos de AWS asociados** (Associated AWS resources)
6. Seleccione el ALB asociado y haga clic en **Desasociar** (Disassociate). Confirme la acción
7. Haga clic en la pestaña **Rules**
8. Seleccione la regla `AWSManagedRulesSQLiRuleSet` y haga clic en **Delete**. Confirme la eliminación
9. Seleccione la regla `AWSManagedRulesCommonRuleSet` y haga clic en **Delete**. Confirme la eliminación
10. Haga clic en **Save** para guardar los cambios
11. Regrese a la lista de Web ACLs, seleccione `waf-tribunal-{nombre-participante}` y haga clic en **Delete**. Confirme la eliminación

### 1.3 Eliminar el plan de backup de AWS Backup

1. Utilice la barra de búsqueda global (parte superior) y escriba `AWS Backup`. Haga clic en el servicio **AWS Backup** en los resultados
2. En el panel de navegación de la izquierda, haga clic en **Planes de backup** (Backup plans)
3. Haga clic en el nombre del plan `backup-tribunal-{nombre-participante}` para abrir su página de detalle
4. En la sección **Asignación de recursos** (Resource assignments), elimine todas las asignaciones de recursos
5. Regrese a la lista de planes de backup, seleccione `backup-tribunal-{nombre-participante}` y haga clic en **Eliminar** (Delete). Confirme la eliminación
6. En el panel de navegación de la izquierda, haga clic en **Almacenes de backup** (Backup vaults)
7. Si se creó un almacén específico para su plan, elimine primero los puntos de recuperación dentro del almacén y luego elimine el almacén

### 1.4 Eliminar la regla de Amazon EventBridge

1. Utilice la barra de búsqueda global (parte superior) y escriba `EventBridge`. Haga clic en el servicio **Amazon EventBridge** en los resultados
2. En el panel de navegación de la izquierda, haga clic en **Reglas** (Rules)
3. Seleccione la regla `regla-hallazgos-{nombre-participante}`
4. Haga clic en **Eliminar** (Delete) y confirme la eliminación

### 1.5 Eliminar el tópico de Amazon SNS

1. Utilice la barra de búsqueda global (parte superior) y escriba `SNS`. Haga clic en el servicio **Amazon SNS** en los resultados
2. En el panel de navegación de la izquierda, haga clic en **Temas** (Topics)
3. Seleccione el tópico `sns-seguridad-{nombre-participante}`
4. Haga clic en **Eliminar** (Delete) y confirme la eliminación escribiendo `eliminar` en el campo de confirmación

---

## Paso 2: Eliminar la Pila de CloudFormation del Participante

Una vez revertidos todos los cambios manuales, proceda a eliminar la pila de CloudFormation:

1. Utilice la barra de búsqueda global (parte superior) y escriba `CloudFormation`. Haga clic en el servicio **CloudFormation** en los resultados
2. En el panel de navegación de la izquierda, haga clic en **Pilas** (Stacks)
3. Localice la pila `cfn-tribunal-{nombre-participante}` en la lista
4. Seleccione la pila marcando el botón de radio junto a su nombre
5. Haga clic en el botón **Eliminar** (Delete)
6. Confirme la eliminación cuando se le solicite

⏱️ **Nota**: La eliminación de la pila puede tardar 10-15 minutos. La pila eliminará automáticamente todos los recursos que desplegó (ALB, EC2, RDS, S3, Lambda, KMS, CloudTrail, Security Groups, IAM Roles). La infraestructura de red preexistente y los servicios de seguridad compartidos NO se ven afectados.

⚠️ **IMPORTANTE**: Elimine ÚNICAMENTE la pila que contenga su sufijo `{nombre-participante}`. Las pilas de otros participantes son recursos compartidos — "Recurso compartido - NO modificar".

---

## Paso 3: Verificar Eliminación

**✓ Verificación**: Confirme que la pila fue eliminada correctamente:

1. En la consola de CloudFormation, confirme que la pila `cfn-tribunal-{nombre-participante}` muestra el estado `DELETE_COMPLETE`
2. Si la pila no aparece en la lista, seleccione el filtro **Eliminadas** (Deleted) para verificar el estado

⚠️ Si la eliminación falla (estado `DELETE_FAILED`), verifique que revirtió todos los cambios manuales del Paso 1. Si el problema persiste, notifique al instructor de inmediato. No intente solucionar este error por su cuenta. Consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) para más información.

---

## Verificación Final

**✓ Verificación**: Confirme que no quedan recursos con su sufijo `{nombre-participante}` en las siguientes consolas:

- **Secrets Manager**: Navegue a **Secrets Manager** > **Secretos**. Busque `{nombre-participante}`. Confirme que no aparecen secretos con su sufijo
- **WAF**: Navegue a **WAF & Shield** > **Web ACLs**. Confirme que no aparecen Web ACLs con su sufijo `{nombre-participante}`
- **Backup**: Navegue a **AWS Backup** > **Planes de backup**. Confirme que no aparecen planes con su sufijo `{nombre-participante}`
- **EventBridge**: Navegue a **Amazon EventBridge** > **Reglas**. Confirme que no aparecen reglas con su sufijo `{nombre-participante}`
- **SNS**: Navegue a **Amazon SNS** > **Temas**. Confirme que no aparecen tópicos con su sufijo `{nombre-participante}`
- **CloudFormation**: Navegue a **CloudFormation** > **Pilas**. Confirme que no aparecen pilas activas con su sufijo `{nombre-participante}`

> **Nota**: La VPC, subredes, Internet Gateway, NAT Gateway y los servicios de seguridad (Config, Inspector, Macie, Security Hub, GuardDuty) son infraestructura compartida desplegada por el instructor. Estos recursos NO deben ser verificados ni eliminados por los participantes.

⚠️ Si no puede eliminar algún recurso, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.
