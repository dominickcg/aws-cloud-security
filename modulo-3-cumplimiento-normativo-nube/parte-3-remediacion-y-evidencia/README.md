# 🔧 Parte 3: Remediación y Evidencia

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Remediar Cifrado en S3](#paso-1-remediar-cifrado-en-s3)
- [Paso 2: Remediar Block Public Access en S3](#paso-2-remediar-block-public-access-en-s3)
- [Paso 3: Verificar Cambio de Estado en AWS Config](#paso-3-verificar-cambio-de-estado-en-aws-config)
- [Paso 4: Generar Evidencia en Audit Manager](#paso-4-generar-evidencia-en-audit-manager)
- [Solución de Problemas](#solución-de-problemas)
- [Siguiente Parte](#siguiente-parte)

## Tiempo Estimado

~25 minutos (sin contar el tiempo de re-evaluación de AWS Config tras las remediaciones)

## Objetivos de Aprendizaje

Al completar esta parte, usted será capaz de:

- Remediar no conformidades de cifrado en buckets S3
- Remediar no conformidades de acceso público en buckets S3
- Verificar el cambio de estado en AWS Config tras la remediación
- Generar evidencia de auditoría en AWS Audit Manager

## Prerrequisitos

Antes de comenzar, asegúrese de haber completado la [Parte 1: Marco de Auditoría](../parte-1-marco-de-auditoria/README.md) y la [Parte 2: Evaluación de Cumplimiento](../parte-2-evaluacion-de-cumplimiento/README.md). Específicamente, debe contar con:

- Los hallazgos clasificados de la Parte 2 (conformidades, no conformidades y observaciones)
- Las reglas de AWS Config en estado de evaluación con recursos no conformes identificados
- La evaluación de AWS Audit Manager activa y recopilando evidencia

## Paso 0: Verificación de Región

Antes de continuar, confirme que está trabajando en la región de AWS correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. Crear recursos en la región incorrecta puede generar confusión y dificultar la limpieza posterior. No intente solucionar este error por su cuenta.

## Paso 1: Remediar Cifrado en S3

### Contexto Normativo

El **Artículo 5.5 de la Ley 29733** (Ley de Protección de Datos Personales) establece que el titular del banco de datos personales debe adoptar **medidas técnicas, organizativas y legales** que garanticen la seguridad de los datos personales. El cifrado en reposo con claves gestionadas por la organización es una medida técnica fundamental para proteger la confidencialidad de los datos personales almacenados en la nube.

Adicionalmente, los **Lineamientos para el uso de Servicios en la Nube para entidades de la Administración Pública del Estado Peruano** (Lineamientos SeGDi) establecen que los datos almacenados en la nube deben estar protegidos mediante **protocolos de cifrado AES de 128 bits o superior** y que la entidad debe mantener **control sobre las claves de cifrado**. Si bien AWS aplica cifrado SSE-S3 por defecto en todos los buckets, este cifrado utiliza claves gestionadas exclusivamente por AWS. Para cumplir con el requerimiento de control organizacional, se debe configurar cifrado con **AWS KMS (SSE-KMS)**, que permite a la entidad gestionar, rotar y auditar sus propias claves.

### Instrucciones

En este paso, remediará la no conformidad de cifrado detectada en el bucket `datos-personales-{nombre-participante}` cambiando el cifrado de SSE-S3 (claves de AWS) a SSE-KMS (claves gestionadas por la entidad) utilizando la clave `aws/s3` administrada por AWS KMS.

1. Utilice la barra de búsqueda global (parte superior) y escriba `S3`. Haga clic en el servicio **S3** en los resultados

2. En la lista de buckets, localice y haga clic en el bucket `datos-personales-{nombre-participante}` (el nombre completo incluirá el ID de cuenta al final)

3. Haga clic en la pestaña **Propiedades** (Properties)

4. Desplácese hasta la sección **Cifrado predeterminado** (Default encryption)

5. Haga clic en el botón **Editar** en la sección de cifrado predeterminado

6. En la página de edición de cifrado:
   - **Tipo de cifrado del lado del servidor**: Seleccione **Cifrado del lado del servidor con claves de AWS Key Management Service (SSE-KMS)**
   - **Clave de AWS KMS**: Seleccione **Elegir entre sus claves de AWS KMS** y seleccione la clave `aws/s3` (clave administrada por AWS KMS)
   - **Clave de bucket**: Mantenga la opción **Habilitar** seleccionada (configuración predeterminada)

7. Haga clic en el botón **Guardar cambios**

**✓ Verificación**: Confirme que el cifrado KMS se habilitó correctamente:
- En la pestaña **Propiedades** del bucket `datos-personales-{nombre-participante}`, la sección **Cifrado predeterminado** ahora muestra **Cifrado del lado del servidor con claves de AWS Key Management Service (SSE-KMS)** con la clave `aws/s3`
- Esto demuestra cumplimiento del requerimiento de los Lineamientos SeGDi de cifrado con claves gestionadas por la organización y del Art. 5.5 de la Ley 29733 sobre medidas técnicas de protección

⚠️ Si recibe un error de permisos al intentar modificar la configuración de cifrado del bucket, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 2: Remediar Block Public Access en S3

### Contexto Normativo

El **Artículo 5.5 de la Ley 29733** establece que se deben adoptar medidas técnicas que garanticen la seguridad de los datos personales y eviten su **alteración, pérdida, tratamiento o acceso no autorizado**, así como su **destrucción** o **divulgación** no autorizada. Bloquear el acceso público a los buckets S3 es una medida técnica directa para prevenir la divulgación y el acceso no autorizado a datos personales y documentos institucionales.

Adicionalmente, el **Artículo 5.2 de la Ley 29733** recomienda que los datos personales sean **cifrados antes de que salgan de la entidad**, reforzando la necesidad de proteger los datos tanto en tránsito como en reposo, y de asegurar que no sean accesibles públicamente sin autorización.

### Instrucciones

En este paso, remediará la no conformidad de acceso público detectada en los buckets `datos-personales-{nombre-participante}` y `documentos-entidad-{nombre-participante}` habilitando Block Public Access en ambos.

### Bucket 1: `datos-personales-{nombre-participante}`

1. Utilice la barra de búsqueda global (parte superior) y escriba `S3`. Haga clic en el servicio **S3** en los resultados (si no se encuentra ya en la consola de S3)

2. En la lista de buckets, localice y haga clic en el bucket `datos-personales-{nombre-participante}`

3. Haga clic en la pestaña **Permisos** (Permissions)

4. En la sección **Bloquear acceso público (configuración del bucket)**, haga clic en el botón **Editar**

5. Marque la casilla **Bloquear todo el acceso público** (Block all public access). Esto habilitará automáticamente las 4 opciones de bloqueo:
   - Bloquear el acceso público a buckets y objetos concedido a través de nuevas listas de control de acceso (ACL)
   - Bloquear el acceso público a buckets y objetos concedido a través de cualquier lista de control de acceso (ACL)
   - Bloquear el acceso público a buckets y objetos concedido a través de nuevas políticas de bucket o punto de acceso públicas
   - Bloquear el acceso público y entre cuentas a buckets y objetos a través de cualquier política de bucket o punto de acceso pública

6. Haga clic en el botón **Guardar cambios**

7. En el cuadro de confirmación que aparece, escriba `confirmar` y haga clic en **Confirmar**

**✓ Verificación**: Confirme que Block Public Access se habilitó correctamente en el primer bucket:
- En la pestaña **Permisos** del bucket `datos-personales-{nombre-participante}`, la sección **Bloquear acceso público** muestra **Activado** con las 4 opciones habilitadas
- El indicador de acceso público del bucket ya no muestra advertencias

### Bucket 2: `documentos-entidad-{nombre-participante}`

8. Regrese a la lista de buckets de S3 haciendo clic en **Buckets** en la ruta de navegación superior (breadcrumb)

9. En la lista de buckets, localice y haga clic en el bucket `documentos-entidad-{nombre-participante}`

10. Haga clic en la pestaña **Permisos** (Permissions)

11. En la sección **Bloquear acceso público (configuración del bucket)**, haga clic en el botón **Editar**

12. Marque la casilla **Bloquear todo el acceso público** (Block all public access) para habilitar las 4 opciones de bloqueo

13. Haga clic en el botón **Guardar cambios**

14. En el cuadro de confirmación que aparece, escriba `confirmar` y haga clic en **Confirmar**

**✓ Verificación**: Confirme que Block Public Access se habilitó correctamente en el segundo bucket:
- En la pestaña **Permisos** del bucket `documentos-entidad-{nombre-participante}`, la sección **Bloquear acceso público** muestra **Activado** con las 4 opciones habilitadas
- El indicador de acceso público del bucket ya no muestra advertencias

⚠️ Si recibe un error de permisos al intentar modificar la configuración de Block Public Access en cualquiera de los buckets, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 3: Verificar Cambio de Estado en AWS Config

### Instrucciones

En este paso, verificará que AWS Config detecta las remediaciones realizadas y actualiza el estado de conformidad de los recursos remediados.

⏱️ **Nota**: AWS Config puede tardar 5-10 minutos en re-evaluar los recursos remediados. Si las reglas aún muestran los recursos como no conformes, puede forzar una re-evaluación manual o esperar el ciclo automático de evaluación.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Config`. Haga clic en el servicio **AWS Config** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Reglas**

3. Haga clic en el nombre de la regla **s3-default-encryption-kms**

4. Verifique si el bucket `datos-personales-{nombre-participante}` ahora aparece como **Conforme** (Compliant)

5. Regrese a la lista de reglas y haga clic en el nombre de la regla **s3-bucket-level-public-access-prohibited**

6. Verifique si los buckets `datos-personales-{nombre-participante}` y `documentos-entidad-{nombre-participante}` ahora aparecen como **Conforme** (Compliant)

### Forzar Re-evaluación Manual (Opcional)

Si después de 5 minutos las reglas aún no reflejan el estado actualizado, puede forzar una re-evaluación manual:

7. En la lista de reglas de AWS Config, seleccione la regla que desea re-evaluar

8. Haga clic en el botón **Acciones** y seleccione **Volver a evaluar** (Re-evaluate)

9. Repita para cada regla que necesite actualización

⏱️ **Nota**: La re-evaluación manual puede tardar 2-3 minutos adicionales en completarse. Observe la columna de estado de la regla hasta que cambie de "Evaluando..." a un resultado definitivo.

**✓ Verificación**: Confirme que AWS Config refleja las remediaciones:
- La regla **s3-default-encryption-kms** muestra el bucket `datos-personales-{nombre-participante}` como **Conforme**
- La regla **s3-bucket-level-public-access-prohibited** muestra los buckets `datos-personales-{nombre-participante}` y `documentos-entidad-{nombre-participante}` como **Conforme**
- La regla **iam-user-mfa-enabled** sigue mostrando el usuario `auditor-{nombre-participante}` como **No conforme** (esta no conformidad no se remedia en este laboratorio)

⚠️ Si después de 10 minutos y una re-evaluación manual las reglas aún no muestran el estado actualizado, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) para escenarios de Config que no actualiza estado tras remediación.

## Paso 4: Generar Evidencia en Audit Manager

### Instrucciones

En este paso, revisará la evaluación creada en la Parte 2 y documentará el estado antes y después de las remediaciones como evidencia de auditoría.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Audit Manager`. Haga clic en el servicio **AWS Audit Manager** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Evaluaciones** (Assessments)

3. Localice y haga clic en la evaluación `evaluacion-cumplimiento-{nombre-participante}` creada en la Parte 2

4. En la página de detalle de la evaluación, explore las pestañas disponibles:
   - **Controles**: Muestra los controles del marco de seguridad y su estado de evaluación
   - **Carpetas de evidencia**: Contiene la evidencia recopilada automáticamente por Audit Manager

5. Haga clic en la pestaña **Carpetas de evidencia** (Evidence folders) para revisar la evidencia recopilada

6. Observe que Audit Manager ha recopilado evidencia de los servicios de AWS configurados en el alcance de la evaluación. Esta evidencia incluye:
   - Configuraciones de recursos capturadas automáticamente
   - Resultados de evaluaciones de AWS Config
   - Hallazgos de Security Hub (si ya están disponibles)

7. Documente el estado antes y después de las remediaciones como referencia para el informe de auditoría de la Parte 4:

| Recurso | Estado Anterior | Remediación Aplicada | Estado Actual |
|---------|----------------|---------------------|---------------|
| Bucket `datos-personales-{nombre-participante}` | No conforme — Cifrado SSE-S3 (claves de AWS) | Cambiado a cifrado SSE-KMS (clave `aws/s3`) | Conforme |
| Bucket `datos-personales-{nombre-participante}` | No conforme — Sin Block Public Access | Habilitado Block Public Access (4 opciones) | Conforme |
| Bucket `documentos-entidad-{nombre-participante}` | No conforme — Sin Block Public Access | Habilitado Block Public Access (4 opciones) | Conforme |

**✓ Verificación**: Confirme que:
- La evaluación `evaluacion-cumplimiento-{nombre-participante}` está activa y muestra evidencia recopilada
- Las carpetas de evidencia contienen registros de configuración de los recursos evaluados
- Ha documentado el estado antes y después de cada remediación para el informe de auditoría

⚠️ Si recibe un error de permisos al acceder a la evaluación o a las carpetas de evidencia en Audit Manager, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Solución de Problemas

Si encuentra dificultades durante esta parte del laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM al modificar configuración de buckets S3
- Errores de permisos al acceder a AWS Audit Manager
- AWS Config no actualiza estado después de re-evaluación manual
- Errores de límites de cuota de AWS

## Siguiente Parte

Con las remediaciones completadas y la evidencia documentada, está listo para establecer la trazabilidad de las acciones realizadas y completar el informe de auditoría en la [Parte 4: Trazabilidad e Informe](../parte-4-trazabilidad-y-auditoria/README.md).
