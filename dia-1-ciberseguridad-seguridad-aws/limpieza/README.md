# 🧹 Limpieza de Recursos - Día 1 (Opcional)

**Nota**: Esta limpieza es opcional. Solo realícela si no continuará con laboratorios posteriores o si el instructor lo indica.

⚠️ **IMPORTANTE**: Elimine ÚNICAMENTE los recursos que contengan su sufijo `{nombre-participante}`. NUNCA modifique ni elimine recursos que no incluyan su sufijo. Los recursos creados por otros participantes o por el instructor son recursos compartidos — "Recurso compartido - NO modificar".

---

## Lab 1.1: Gestión de Identidad y Acceso con AWS IAM

Elimine los siguientes recursos en el orden indicado para evitar errores de dependencia:

1. **Desvincular la política `iam-legacy-admin-policy-{nombre-participante}` del rol `iam-cross-account-role-{nombre-participante}`**:
   - Utilice la barra de búsqueda global (parte superior) y escriba `IAM`. Haga clic en el servicio **IAM** en los resultados
   - En el panel de navegación de la izquierda, haga clic en **Roles**
   - Utilice la barra de búsqueda y escriba `iam-cross-account-role-{nombre-participante}`. Haga clic en el nombre del rol para abrir su página de detalle
   - En la pestaña **Permisos**, localice la política `iam-legacy-admin-policy-{nombre-participante}`
   - Haga clic en el botón **Eliminar** (o **Desvincular**) junto a la política para desvincularla del rol
   - Confirme la acción cuando se le solicite

2. **Eliminar el rol `iam-cross-account-role-{nombre-participante}`**:
   - En el panel de navegación de la izquierda, haga clic en **Roles**
   - Utilice la barra de búsqueda y escriba `iam-cross-account-role-{nombre-participante}`
   - Seleccione el rol marcando la casilla junto a su nombre
   - Haga clic en el botón **Eliminar**
   - Escriba el nombre del rol `iam-cross-account-role-{nombre-participante}` para confirmar la eliminación y haga clic en **Eliminar**

3. **Eliminar el usuario `iam-junior-auditor-{nombre-participante}`**:
   - En el panel de navegación de la izquierda, haga clic en **Usuarios**
   - Utilice la barra de búsqueda y escriba `iam-junior-auditor-{nombre-participante}`
   - Seleccione el usuario marcando la casilla junto a su nombre
   - Haga clic en el botón **Eliminar**
   - Escriba el nombre del usuario `iam-junior-auditor-{nombre-participante}` para confirmar la eliminación y haga clic en **Eliminar**

4. **Eliminar la política `iam-legacy-admin-policy-{nombre-participante}`**:
   - En el panel de navegación de la izquierda, haga clic en **Políticas**
   - Utilice la barra de búsqueda y escriba `iam-legacy-admin-policy-{nombre-participante}`
   - Haga clic en el nombre de la política para abrir su página de detalle
   - Haga clic en el botón **Eliminar** (o en el menú **Acciones** y seleccione **Eliminar**)
   - Confirme la eliminación cuando se le solicite

5. **Eliminar el analizador de IAM Access Analyzer `iam-unused-access-analyzer-{nombre-participante}`**:
   - En el panel de navegación de la izquierda, haga clic en **Access Analyzer**
   - En la lista de analizadores, localice `iam-unused-access-analyzer-{nombre-participante}`
   - Seleccione el analizador y haga clic en el botón **Eliminar**
   - Confirme la eliminación cuando se le solicite

---

## Lab 1.2: Protección de Infraestructura con AWS WAF y AWS Network Firewall

Elimine los recursos del Lab 1.2 en el orden indicado. Es necesario revertir los cambios manuales antes de eliminar la pila de CloudFormation para evitar errores de dependencia.

> **Nota**: La infraestructura de red preexistente (VPC, subredes, Internet Gateway, NAT Gateway) es un recurso compartido desplegado por el instructor. NO se ve afectada por la eliminación de la pila y NO debe ser eliminada.

1. **Revertir reglas del WAF**:
   - Utilice la barra de búsqueda global (parte superior) y escriba `WAF`. Haga clic en el servicio **WAF & Shield** en los resultados
   - En el panel de navegación de la izquierda, haga clic en **Web ACLs**
   - Asegúrese de que la región seleccionada sea la correcta (la misma utilizada durante el laboratorio)
   - Haga clic en el nombre del WebACL `waf-webacl-{nombre-participante}` para abrir su página de detalle
   - Haga clic en la pestaña **Rules**
   - Seleccione la regla `AWSManagedRulesSQLiRuleSet` y haga clic en **Delete**. Confirme la eliminación
   - Seleccione la regla `AWSManagedRulesCommonRuleSet` y haga clic en **Delete**. Confirme la eliminación
   - Haga clic en **Save** para guardar los cambios en el WebACL

2. **Revertir regla del Network Firewall**:
   - Utilice la barra de búsqueda global (parte superior) y escriba `VPC`. Haga clic en el servicio **VPC** en los resultados
   - En el panel de navegación de la izquierda, desplácese hasta la sección **Network Firewall** y haga clic en **Network Firewall rule groups**
   - Haga clic en el nombre del grupo de reglas `anfw-rules-{nombre-participante}` para abrir su página de detalle
   - Localice la regla de Domain List que bloquea `example.com` y elimínela
   - Confirme la eliminación cuando se le solicite

3. **Eliminar la pila de CloudFormation**:
   - Utilice la barra de búsqueda global (parte superior) y escriba `CloudFormation`. Haga clic en el servicio **CloudFormation** en los resultados
   - En el panel de navegación de la izquierda, haga clic en **Pilas**
   - Localice la pila `cfn-infra-segura-{nombre-participante}` en la lista
   - Seleccione la pila marcando el botón de radio junto a su nombre
   - Haga clic en el botón **Eliminar**
   - Confirme la eliminación cuando se le solicite

   ⏱️ **Nota**: La eliminación de la pila puede tardar 10-15 minutos. La pila eliminará automáticamente todos los recursos que desplegó (ALB, EC2, RDS, WAF WebACL, Network Firewall, Security Groups, IAM Role). La infraestructura de red preexistente (VPC, subredes, Internet Gateway, NAT Gateway) NO se ve afectada.

   ⚠️ **IMPORTANTE**: Elimine ÚNICAMENTE la pila que contenga su sufijo `{nombre-participante}`. Las pilas de otros participantes son recursos compartidos — "Recurso compartido - NO modificar".

4. **Verificar eliminación**:
   - En la consola de CloudFormation, confirme que la pila `cfn-infra-segura-{nombre-participante}` muestra el estado `DELETE_COMPLETE`
   - Si la pila no aparece en la lista, seleccione el filtro **Eliminadas** para verificar el estado

   ⚠️ Si la eliminación falla (estado `DELETE_FAILED`), verifique que revirtió los cambios manuales del paso 1 y 2. Si el problema persiste, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

---

## Verificación Final

**✓ Verificación**: Confirme que no quedan recursos con su sufijo `{nombre-participante}` en las siguientes consolas:

**Lab 1.1 — IAM**:
- En el panel de navegación de la izquierda, haga clic en **Políticas**. Utilice la barra de búsqueda y escriba `{nombre-participante}`. Confirme que no aparecen políticas con su sufijo
- En el panel de navegación de la izquierda, haga clic en **Roles**. Utilice la barra de búsqueda y escriba `{nombre-participante}`. Confirme que no aparecen roles con su sufijo
- En el panel de navegación de la izquierda, haga clic en **Usuarios**. Utilice la barra de búsqueda y escriba `{nombre-participante}`. Confirme que no aparecen usuarios con su sufijo
- En el panel de navegación de la izquierda, haga clic en **Access Analyzer**. Confirme que no aparecen analizadores con su sufijo `{nombre-participante}`

**Lab 1.2 — EC2, RDS, WAF, Network Firewall**:
- Utilice la barra de búsqueda global y escriba `EC2`. En el panel de navegación de la izquierda, haga clic en **Instancias**. Utilice la barra de búsqueda y escriba `{nombre-participante}`. Confirme que no aparecen instancias con su sufijo
- Utilice la barra de búsqueda global y escriba `RDS`. En el panel de navegación de la izquierda, haga clic en **Bases de datos**. Utilice la barra de búsqueda y escriba `{nombre-participante}`. Confirme que no aparecen bases de datos con su sufijo
- Utilice la barra de búsqueda global y escriba `WAF`. En el panel de navegación de la izquierda, haga clic en **Web ACLs**. Confirme que no aparecen WebACLs con su sufijo `{nombre-participante}`
- Utilice la barra de búsqueda global y escriba `VPC`. En el panel de navegación de la izquierda, desplácese hasta **Network Firewall** y haga clic en **Firewalls**. Confirme que no aparecen firewalls con su sufijo `{nombre-participante}`

> **Nota**: La VPC, subredes, Internet Gateway y NAT Gateway son infraestructura de red preexistente compartida entre todos los participantes. Estos recursos NO deben ser verificados ni eliminados.

⚠️ Si no puede eliminar algún recurso, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.
