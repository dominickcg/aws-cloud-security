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

## Verificación Final

**✓ Verificación**: Confirme que no quedan recursos con su sufijo `{nombre-participante}` en la consola de IAM:

- En el panel de navegación de la izquierda, haga clic en **Políticas**. Utilice la barra de búsqueda y escriba `{nombre-participante}`. Confirme que no aparecen políticas con su sufijo
- En el panel de navegación de la izquierda, haga clic en **Roles**. Utilice la barra de búsqueda y escriba `{nombre-participante}`. Confirme que no aparecen roles con su sufijo
- En el panel de navegación de la izquierda, haga clic en **Usuarios**. Utilice la barra de búsqueda y escriba `{nombre-participante}`. Confirme que no aparecen usuarios con su sufijo
- En el panel de navegación de la izquierda, haga clic en **Access Analyzer**. Confirme que no aparecen analizadores con su sufijo `{nombre-participante}`

⚠️ Si no puede eliminar algún recurso, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.
