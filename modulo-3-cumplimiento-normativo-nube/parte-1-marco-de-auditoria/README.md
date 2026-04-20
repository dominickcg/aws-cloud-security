# 🔍 Parte 1: Marco de Auditoría

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Desplegar Infraestructura con CloudFormation](#paso-1-desplegar-infraestructura-con-cloudformation)
- [Paso 2: Verificar Despliegue](#paso-2-verificar-despliegue)
- [Paso 3: Verificar Certificaciones en AWS Artifact](#paso-3-verificar-certificaciones-en-aws-artifact)
- [Paso 4: Configurar Reglas de AWS Config](#paso-4-configurar-reglas-de-aws-config)
- [Paso 5: Verificar CloudTrail](#paso-5-verificar-cloudtrail)
- [Solución de Problemas](#solución-de-problemas)
- [Siguiente Parte](#siguiente-parte)

## Tiempo Estimado

~25 minutos (sin contar el tiempo de creación de la pila de CloudFormation ni la evaluación inicial de AWS Config)

## Objetivos de Aprendizaje

Al completar esta parte, usted será capaz de:

- Desplegar infraestructura con recursos intencionalmente no conformes para ejercicios de auditoría
- Verificar certificaciones del proveedor de nube en AWS Artifact
- Configurar reglas de AWS Config mapeadas a controles normativos peruanos
- Verificar la trazabilidad con AWS CloudTrail

## Prerrequisitos

Antes de comenzar, asegúrese de contar con lo siguiente:

- Acceso a la consola de AWS con las credenciales proporcionadas por el instructor
- Región de AWS correcta configurada (será indicada por el instructor)
- Su identificador de participante (`{nombre-participante}`) que utilizará como sufijo en todos los recursos que cree durante el laboratorio
- AWS Config Recorder habilitado en la cuenta/región (configurado previamente por el instructor)

## Paso 0: Verificación de Región

Antes de crear cualquier recurso, es fundamental confirmar que está trabajando en la región de AWS correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. Crear recursos en la región incorrecta puede generar confusión y dificultar la limpieza posterior. No intente solucionar este error por su cuenta.

## Paso 1: Desplegar Infraestructura con CloudFormation

En este paso, desplegará la infraestructura de auditoría mediante la plantilla de CloudFormation `infra-cumplimiento.yaml`. Esta plantilla crea recursos intencionalmente no conformes que servirán como objeto de los ejercicios de auditoría de cumplimiento normativo.

1. Utilice la barra de búsqueda global (parte superior) y escriba `CloudFormation`. Haga clic en el servicio **CloudFormation** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Pilas**

3. Haga clic en el botón **Crear pila** y seleccione la opción **Con recursos nuevos (estándar)**

4. Descargue el archivo de plantilla [`infra-cumplimiento.yaml`](../infraestructura/infra-cumplimiento.yaml) a su computadora local. Este archivo contiene la definición de la infraestructura con recursos no conformes para los ejercicios de auditoría

5. En la sección **Especificar plantilla**, seleccione **Cargar un archivo de plantilla**

6. Haga clic en el botón **Elegir archivo** y seleccione el archivo `infra-cumplimiento.yaml` que descargó en el paso anterior

7. Haga clic en el botón **Siguiente**

8. En la página **Especificar los detalles de la pila**, configure los siguientes parámetros:
   - **Nombre de la pila**: `cfn-cumplimiento-{nombre-participante}`
   - **NombreParticipante**: Ingrese su identificador de participante (por ejemplo: `luis`, `maria`). Este valor se utilizará como sufijo en todos los recursos desplegados. Solo se permiten letras minúsculas, números y guiones.

9. Haga clic en el botón **Siguiente**

10. En la página **Configurar opciones de pila**, mantenga las opciones predeterminadas y haga clic en **Siguiente**

11. En la página **Revisar y crear**, desplácese hasta la parte inferior. Marque la casilla **Reconozco que AWS CloudFormation podría crear recursos de IAM con nombres personalizados** y haga clic en el botón **Enviar**

⏱️ **Nota**: La creación de la pila puede tardar 3-5 minutos. El trail de CloudTrail y su bucket asociado son los recursos que más tiempo requieren para su aprovisionamiento.

**Mientras espera**, puede:
- Revisar la pestaña **Eventos** de la pila para observar el progreso de la creación de cada recurso
- Revisar la pestaña **Plantilla** para examinar la infraestructura que se está desplegando

⚠️ Si la pila muestra el estado `ROLLBACK_COMPLETE` o `CREATE_FAILED`, verifique los eventos de error en la pestaña **Eventos**. Las causas más comunes son: nombre de pila duplicado o parámetro con caracteres no permitidos. Si el error menciona permisos insuficientes o límites de cuota, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 2: Verificar Despliegue

Una vez que la pila alcance el estado `CREATE_COMPLETE`, verifique que la infraestructura se desplegó correctamente.

**✓ Verificación**: Confirme que la pila de CloudFormation se creó exitosamente:

1. En la consola de CloudFormation, en el panel de navegación de la izquierda, haga clic en **Pilas**. Localice la pila `cfn-cumplimiento-{nombre-participante}` y confirme que su estado es **CREATE_COMPLETE**

2. Haga clic en el nombre de la pila para abrir su detalle. En la pestaña **Salidas** (Outputs), localice los siguientes valores que utilizará en las partes siguientes del laboratorio:
   - **BucketDatosPersonalesName**: Nombre del bucket S3 de datos personales (no conforme — sin cifrado KMS, sin Block Public Access)
   - **BucketDocumentosName**: Nombre del bucket S3 de documentos (no conforme — sin Block Public Access)
   - **UsuarioAuditoriaName**: Nombre del usuario IAM de auditoría (no conforme — sin MFA)
   - **TrailAuditoriaName**: Nombre del trail de CloudTrail (conforme)
   - **BucketCloudTrailName**: Nombre del bucket S3 para logs de CloudTrail (conforme)

3. Anote estos nombres de recursos. Los utilizará para verificar las reglas de AWS Config en los pasos siguientes.

**✓ Verificación**: Confirme que:
- La pila `cfn-cumplimiento-{nombre-participante}` está en estado **CREATE_COMPLETE**
- La pestaña **Salidas** muestra los 5 recursos desplegados

## Paso 3: Verificar Certificaciones en AWS Artifact

### Contexto Normativo

Los **Lineamientos para el uso de Servicios en la Nube para entidades de la Administración Pública del Estado Peruano** (Lineamientos SeGDi) establecen que el proveedor de servicios en la nube debe contar con certificaciones internacionales que garanticen la seguridad de la información. Específicamente, se requiere que el proveedor demuestre cumplimiento con:

- **ISO/IEC 27001**: Sistema de gestión de seguridad de la información
- **ISO/IEC 27017**: Controles de seguridad para servicios en la nube
- **ISO/IEC 27018**: Protección de datos personales en la nube pública

Estas certificaciones son el primer elemento que debe verificar el equipo de seguridad de una entidad pública antes de utilizar servicios en la nube.

### Instrucciones

En este paso, verificará que AWS cuenta con las certificaciones ISO exigidas por los Lineamientos SeGDi.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Artifact`. Haga clic en el servicio **AWS Artifact** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Informes** (Reports)

3. En la lista de informes disponibles, busque los informes de certificación ISO:
   - Busque informes que contengan **ISO/IEC 27001** en su título
   - Busque informes que contengan **ISO/IEC 27017** en su título
   - Busque informes que contengan **ISO/IEC 27018** en su título

4. Haga clic en uno de los informes ISO para ver sus detalles. Observe que el informe incluye:
   - El alcance de la certificación
   - La entidad certificadora
   - La fecha de vigencia

5. Para descargar un informe, acepte los términos y condiciones del acuerdo de no divulgación (NDA) si se le solicita

**✓ Verificación**: Confirme que:
- AWS Artifact muestra informes de cumplimiento ISO/IEC 27001, 27017 y 27018
- Los informes están vigentes y corresponden a certificaciones actuales
- Esto demuestra que AWS como proveedor cumple con el lineamiento de certificaciones de los Lineamientos SeGDi

## Paso 4: Configurar Reglas de AWS Config

En este paso, configurará reglas de AWS Config que evalúan automáticamente los recursos de la cuenta contra controles normativos específicos. Cada regla mapea directamente a un requerimiento de la normativa peruana.

### Regla 1: s3-default-encryption-kms

#### Contexto Normativo

Los **Lineamientos SeGDi** establecen que los datos almacenados en la nube deben estar protegidos mediante **protocolos de cifrado AES de 128 bits o superior** y que la entidad debe mantener **control sobre las claves de cifrado**. Si bien AWS aplica cifrado SSE-S3 por defecto en todos los buckets, este cifrado utiliza claves gestionadas exclusivamente por AWS sin control de la entidad. Para cumplir con el requerimiento de control organizacional sobre las claves, se requiere cifrado con **AWS Key Management Service (KMS)**, que permite a la entidad gestionar, rotar y auditar sus propias claves de cifrado.

#### Instrucciones

1. Utilice la barra de búsqueda global (parte superior) y escriba `Config`. Haga clic en el servicio **AWS Config** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Reglas**

3. Haga clic en el botón **Agregar regla**

4. En la página **Especificar tipo de regla**, seleccione **Agregar regla administrada de AWS**

5. En el campo de búsqueda, escriba `s3-default-encryption-kms`

6. Seleccione la regla **s3-default-encryption-kms** de la lista de resultados

7. Haga clic en **Siguiente**

8. En la página **Configurar regla**, mantenga los valores predeterminados:
   - **Nombre de la regla**: `s3-default-encryption-kms`
   - **Ámbito de los cambios**: Recursos — `AWS S3 Bucket`

9. Haga clic en **Siguiente**

10. En la página **Revisar y crear**, verifique la configuración y haga clic en **Guardar**

### Regla 2: s3-bucket-level-public-access-prohibited

#### Contexto Normativo

El **Artículo 5.5 de la Ley 29733** (Ley de Protección de Datos Personales) establece que el titular del banco de datos personales debe adoptar **medidas técnicas, organizativas y legales que garanticen la seguridad de los datos personales** y eviten su alteración, pérdida, tratamiento o acceso no autorizado. Bloquear el acceso público a los buckets S3 es una medida técnica directa para cumplir con este artículo.

#### Instrucciones

1. En la consola de AWS Config, en el panel de navegación de la izquierda, haga clic en **Reglas**

2. Haga clic en el botón **Agregar regla**

3. En la página **Especificar tipo de regla**, seleccione **Agregar regla administrada de AWS**

4. En el campo de búsqueda, escriba `s3-bucket-level-public-access-prohibited`

5. Seleccione la regla **s3-bucket-level-public-access-prohibited** de la lista de resultados

6. Haga clic en **Siguiente**

7. En la página **Configurar regla**, mantenga los valores predeterminados:
   - **Nombre de la regla**: `s3-bucket-level-public-access-prohibited`
   - **Ámbito de los cambios**: Recursos — `AWS S3 Bucket`

8. Haga clic en **Siguiente**

9. En la página **Revisar y crear**, verifique la configuración y haga clic en **Guardar**

### Regla 3: iam-user-mfa-enabled

#### Contexto Normativo

Los **Lineamientos SeGDi** establecen requerimientos de **gestión de identidad y control de acceso** para los servicios en la nube. La autenticación multifactor (MFA) es un control fundamental que garantiza que el acceso a los recursos de la nube requiera más de un factor de autenticación, reduciendo el riesgo de acceso no autorizado por credenciales comprometidas.

#### Instrucciones

1. En la consola de AWS Config, en el panel de navegación de la izquierda, haga clic en **Reglas**

2. Haga clic en el botón **Agregar regla**

3. En la página **Especificar tipo de regla**, seleccione **Agregar regla administrada de AWS**

4. En el campo de búsqueda, escriba `iam-user-mfa-enabled`

5. Seleccione la regla **iam-user-mfa-enabled** de la lista de resultados

6. Haga clic en **Siguiente**

7. En la página **Configurar regla**, mantenga los valores predeterminados:
   - **Nombre de la regla**: `iam-user-mfa-enabled`
   - **Ámbito de los cambios**: Recursos — `AWS IAM User`

8. Haga clic en **Siguiente**

9. En la página **Revisar y crear**, verifique la configuración y haga clic en **Guardar**

---

⏱️ **Nota**: Las reglas de AWS Config pueden tardar 5-10 minutos en completar la evaluación inicial de los recursos. Mientras espera, puede continuar con el Paso 5 y luego regresar a verificar los resultados.

---

### Verificación de Reglas de AWS Config

Una vez que las reglas hayan completado su evaluación inicial, verifique los resultados.

**✓ Verificación**: Confirme que las reglas de AWS Config detectan recursos no conformes:

1. En la consola de AWS Config, haga clic en **Reglas** en el panel de navegación de la izquierda

2. Verifique que las tres reglas muestran el estado **No conforme** (Non-compliant):
   - **s3-default-encryption-kms**: Debe detectar el bucket `datos-personales-{nombre-participante}` como no conforme (cifrado con SSE-S3 en lugar de KMS)
   - **s3-bucket-level-public-access-prohibited**: Debe detectar los buckets `datos-personales-{nombre-participante}` y `documentos-entidad-{nombre-participante}` como no conformes (sin Block Public Access)
   - **iam-user-mfa-enabled**: Debe detectar el usuario `auditor-{nombre-participante}` como no conforme (sin MFA)

3. Haga clic en el nombre de cualquier regla para ver los recursos evaluados y su estado de conformidad

**✓ Verificación**: Confirme que:
- Las tres reglas están en estado **No conforme**
- Los recursos no conformes corresponden a los desplegados por su pila de CloudFormation
- Esto demuestra que AWS Config puede detectar automáticamente violaciones a los controles normativos peruanos

⚠️ Si las reglas no muestran resultados de evaluación después de 10 minutos, o si aparecen errores de evaluación, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md). Si el problema está relacionado con permisos o el Config Recorder no está activo, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 5: Verificar CloudTrail

### Contexto Normativo

El **Artículo 5.6 de la Ley 29733** establece que se deben implementar **mecanismos para la comunicación de violaciones de seguridad** que afecten datos personales. Para poder comunicar una violación de seguridad, primero es necesario contar con un registro completo de todas las acciones realizadas sobre los recursos que almacenan datos personales. AWS CloudTrail proporciona esta trazabilidad al registrar todas las llamadas a la API de AWS.

### Instrucciones

En este paso, verificará que el trail de CloudTrail desplegado por la plantilla está activo y registrando eventos.

1. Utilice la barra de búsqueda global (parte superior) y escriba `CloudTrail`. Haga clic en el servicio **CloudTrail** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Trails**

3. Localice el trail `trail-cumplimiento-{nombre-participante}` en la lista

4. Haga clic en el nombre del trail para ver su configuración

5. Verifique los siguientes elementos:
   - **Estado del registro**: Debe mostrar **Registro activado** (Logging enabled)
   - **Bucket de S3**: Debe apuntar a `trail-cumplimiento-{nombre-participante}-{account-id}`
   - **Región**: Debe corresponder a la región del laboratorio

6. En el panel de navegación de la izquierda, haga clic en **Historial de eventos** (Event history)

7. Observe que CloudTrail ya está registrando eventos de la cuenta. Puede filtrar por:
   - **Nombre del evento**: Para buscar acciones específicas (por ejemplo: `CreateBucket`, `CreateUser`)
   - **Nombre del recurso**: Para buscar eventos relacionados con sus recursos

**✓ Verificación**: Confirme que:
- El trail `trail-cumplimiento-{nombre-participante}` está en estado **Registro activado**
- El historial de eventos muestra actividad reciente en la cuenta
- Esto demuestra que se cuenta con el mecanismo de trazabilidad exigido por el Art. 5.6 de la Ley 29733

## Solución de Problemas

Si encuentra dificultades durante esta parte del laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM
- Errores de límites de cuota de AWS
- AWS Config Recorder no activo en la cuenta

## Siguiente Parte

Con el marco de auditoría establecido (certificaciones verificadas, reglas de Config configuradas y CloudTrail activo), está listo para ejecutar la evaluación automatizada de cumplimiento en la [Parte 2: Evaluación de Cumplimiento](../parte-2-evaluacion-de-cumplimiento/README.md).
