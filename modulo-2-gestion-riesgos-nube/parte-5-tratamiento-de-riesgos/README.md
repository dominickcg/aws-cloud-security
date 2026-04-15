# 🛡️ Parte 5: Tratamiento de Riesgos

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Tratamiento 1 — AWS Secrets Manager (R-03, R-05, R-23, R-24)](#paso-1-tratamiento-1--aws-secrets-manager-r-03-r-05-r-23-r-24)
- [Paso 2: Tratamiento 2 — AWS WAF (R-02, R-04, R-08)](#paso-2-tratamiento-2--aws-waf-r-02-r-04-r-08)
- [Paso 3: Tratamiento 3 — S3 Object Lock (R-11, R-12)](#paso-3-tratamiento-3--s3-object-lock-r-11-r-12)
- [Paso 4: Tratamiento 4 — AWS Backup (R-07, R-12)](#paso-4-tratamiento-4--aws-backup-r-07-r-12)
- [Paso 5: Mapeo con la Cloud Controls Matrix (CCM) v4](#paso-5-mapeo-con-la-cloud-controls-matrix-ccm-v4)
- [Solución de Problemas](#solución-de-problemas)

## Tiempo Estimado

~35 minutos

## Objetivos de Aprendizaje

Al completar esta parte, usted será capaz de:

- Implementar controles de seguridad reales en AWS para tratar los riesgos priorizados en la Parte 4
- Comprender cómo cada servicio de AWS reduce la probabilidad o el impacto de riesgos específicos
- Verificar la efectividad de cada control implementado mediante puntos de verificación
- Mapear los servicios de AWS implementados contra los dominios de la Cloud Controls Matrix (CCM) v4

## Prerrequisitos

Antes de comenzar, asegúrese de contar con lo siguiente:

- Parte 4 completada: riesgos evaluados, clasificados y priorizados
- Pila `cfn-tribunal-{nombre-participante}` en estado **CREATE_COMPLETE**
- Portal web accesible a través de la URL del ALB
- Documento de etapa [etapa-3-tratamiento.md](./etapa-3-tratamiento.md) disponible para consulta
- Material de referencia disponible:
  - [Referencia CCM](../materiales/referencia-ccm.md)
  - [Referencia ISO 27017](../materiales/referencia-iso27017.md)

## Paso 0: Verificación de Región

Antes de implementar los controles de tratamiento, confirme que está trabajando en la región correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. Los recursos de tratamiento deben crearse en la misma región que la infraestructura del tribunal. No intente solucionar este error por su cuenta.

---

> **De la evaluación al tratamiento: implementar controles reales**
>
> En la Parte 4, clasificó los riesgos y priorizó los que requieren tratamiento. Ahora, en la Etapa 3 del proceso de ISO/IEC 27005:2022, implementará controles de seguridad reales en AWS para **mitigar** (reducir la probabilidad o el impacto) de los riesgos priorizados.
>
> Implementará 4 controles en orden de prioridad, cada uno tratando un grupo específico de riesgos. Después de cada control, verificará que la implementación fue exitosa.

## Paso 1: Tratamiento 1 — AWS Secrets Manager (R-03, R-05, R-23, R-24)

> **¿Por qué este tratamiento es Prioridad 1?**
>
> En la Parte 4, identificó la cadena de riesgo R-03 → R-23 → R-05 → R-06 como el vector de ataque más crítico. La raíz de esta cadena es la credencial de RDS almacenada en texto plano en las instancias EC2 (R-23). Cualquier atacante que comprometa una instancia EC2 puede leer esta credencial y acceder directamente a la base de datos con PII sensible de recurrentes.
>
> **AWS Secrets Manager** resuelve este problema reemplazando la credencial en texto plano por un secreto gestionado, cifrado con KMS, con rotación automática. Este único control rompe la cadena completa y trata simultáneamente R-03, R-05, R-23 y R-24.
>
> **Efecto sobre el riesgo**:
> - Reduce la probabilidad de R-03 y R-23 de "Muy probable" a "Posible" (la credencial ya no está expuesta en EC2)
> - Reduce la probabilidad de R-05 de "Muy probable" a "Posible" (el acceso a RDS requiere acceso al secreto gestionado)
> - Elimina R-24 (la rotación automática invalida credenciales comprometidas)

### Crear el secreto en AWS Secrets Manager

1. Utilice la barra de búsqueda global (parte superior) y escriba `Secrets Manager`. Haga clic en el servicio **Secrets Manager** en los resultados

2. Haga clic en el botón naranja **Almacenar un nuevo secreto** (Store a new secret)

3. En la página **Elegir tipo de secreto** (Choose secret type):
   - **Tipo de secreto**: Seleccione **Credenciales para base de datos de Amazon RDS**
   - **Nombre de usuario**: Escriba `admin`
   - **Contraseña**: Escriba la misma contraseña que utilizó como parámetro `ContrasenaRDS` al crear la pila de CloudFormation
   - **Base de datos**: En la lista de bases de datos, seleccione la instancia RDS de su pila (busque el nombre que contiene `{nombre-participante}`)

4. Haga clic en **Siguiente** (Next)

5. En la página **Configurar secreto** (Configure secret):
   - **Nombre del secreto**: Escriba `secreto-rds-{nombre-participante}`
   - **Descripción**: Escriba `Credencial maestra de RDS para el portal del tribunal`

6. Haga clic en **Siguiente** (Next)

### Configurar rotación automática

7. En la página **Configurar rotación** (Configure rotation):
   - **Rotación automática**: Active la opción **Activar la rotación automática**
   - **Programación de rotación**: Seleccione **Días** y escriba `30` (rotación cada 30 días)
   - **Función de rotación**: Seleccione **Crear una función de rotación** si está disponible, o seleccione la opción recomendada por la consola

⚠️ Si recibe un error al configurar la rotación automática, puede deberse a permisos insuficientes. Notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

8. Haga clic en **Siguiente** (Next)

9. Revise la configuración en la página de resumen y haga clic en **Almacenar** (Store)

⏱️ La creación del secreto y la configuración de la función de rotación pueden tardar 1-2 minutos.

### Verificar que la credencial ya no está en texto plano

10. Regrese a la lista de secretos en Secrets Manager y haga clic en el secreto `secreto-rds-{nombre-participante}`

11. En la sección **Valor del secreto** (Secret value), haga clic en **Recuperar valor del secreto** (Retrieve secret value). Observe que:
    - La credencial está almacenada de forma cifrada y gestionada por Secrets Manager
    - El secreto incluye los campos `username`, `password`, `host`, `port` y `dbname`
    - La rotación automática está configurada (visible en la sección **Programación de rotación**)

12. Ahora verifique que la credencial original sigue en texto plano en EC2 (esta es la vulnerabilidad que Secrets Manager reemplaza):
    - Utilice la barra de búsqueda global y escriba `EC2`. Haga clic en el servicio **EC2**
    - En el panel de navegación de la izquierda, haga clic en **Instancias**
    - Seleccione una de las instancias de su pila (busque el nombre que contiene `{nombre-participante}`)
    - Haga clic en **Acciones** > **Datos de usuario** (o en la pestaña **Detalles avanzados** > **Datos de usuario**)
    - Observe que el script UserData contiene la contraseña de RDS en texto plano en el archivo `db-config.php`

    > En un entorno de producción, el siguiente paso sería modificar la aplicación para que obtenga la credencial desde Secrets Manager en lugar del archivo local. Para este laboratorio, la creación del secreto demuestra el control de tratamiento.

**✓ Verificación**: Confirme que:
- El secreto `secreto-rds-{nombre-participante}` existe en AWS Secrets Manager
- El secreto contiene las credenciales de la base de datos RDS (username, password, host, port)
- La rotación automática está configurada (cada 30 días)
- Comprende que la credencial en texto plano en EC2 es la vulnerabilidad que este control reemplaza

---

## Paso 2: Tratamiento 2 — AWS WAF (R-02, R-04, R-08)

> **¿Por qué este tratamiento es Prioridad 2?**
>
> El portal web del tribunal es el punto de entrada público y actualmente no cuenta con protección contra ataques web. En la Parte 4, clasificó R-08 (inyección SQL) como **Inaceptable** porque un atacante podría manipular las consultas SQL del formulario de búsqueda para acceder o modificar datos jurisdiccionales y PII directamente en la base de datos.
>
> **AWS WAF** (Web Application Firewall) filtra el tráfico malicioso antes de que llegue a las instancias EC2. Las reglas administradas de AWS detectan y bloquean automáticamente patrones de inyección SQL, cross-site scripting (XSS) y otras amenazas web conocidas.
>
> **Efecto sobre el riesgo**:
> - Reduce la probabilidad de R-08 de "Probable" a "Posible" (el tráfico malicioso se filtra antes de llegar a la aplicación)
> - Reduce la probabilidad de R-04 de "Probable" a "Posible" (las reglas bloquean vectores de ataque comunes)
> - Reduce el impacto de R-02 (WAF filtra tráfico malicioso a nivel de aplicación)

### Crear la Web ACL

1. Utilice la barra de búsqueda global (parte superior) y escriba `WAF`. Haga clic en el servicio **WAF & Shield** en los resultados

   > **Nota**: AWS WAF ha introducido una nueva experiencia de consola que utiliza el término "protection packs" (paquetes de protección) en lugar de "Web ACLs". Si ve la nueva interfaz, los pasos equivalentes son: **Resources & protection packs** → **Add protection pack**. Los pasos a continuación describen el flujo clásico que sigue disponible.

2. En el panel de navegación de la izquierda, haga clic en **Web ACLs**

3. Haga clic en el botón naranja **Create web ACL**

4. En la página **Describe web ACL and associate it to AWS resources**:
   - **Resource type**: Seleccione **Regional resources (Application Load Balancer, API Gateway, AWS AppSync)**
   - **Name**: Escriba `waf-tribunal-{nombre-participante}`
   - **Description**: Escriba `Protección WAF para el portal del tribunal`
   - **CloudWatch metric name**: Se completará automáticamente

5. En la sección **Associated AWS resources**, haga clic en **Add AWS resources**:
   - Seleccione **Application Load Balancer**
   - Marque la casilla del ALB de su pila (busque el nombre que contiene `{nombre-participante}`)
   - Haga clic en **Add**

6. Haga clic en **Next**

### Agregar reglas administradas

7. En la página **Add rules and rule groups**, haga clic en **Add rules** y seleccione **Add managed rule groups**

8. Expanda la sección **AWS managed rule groups** y active las siguientes reglas:
   - **SQL database** (`AWSManagedRulesSQLiRuleSet`): Haga clic en **Add to web ACL**
     - Esta regla detecta y bloquea patrones de inyección SQL en los parámetros de la solicitud
   - **Core rule set** (`AWSManagedRulesCommonRuleSet`): Haga clic en **Add to web ACL**
     - Esta regla protege contra amenazas web comunes incluyendo cross-site scripting (XSS), inclusión de archivos y otras técnicas de ataque

9. Haga clic en **Add rules** para confirmar la selección

10. En la sección **Default web ACL action for requests that don't match any rules**:
    - Seleccione **Allow** (permitir el tráfico que no coincida con ninguna regla de bloqueo)

11. Haga clic en **Next**

12. En la página **Set rule priority**, mantenga el orden por defecto y haga clic en **Next**

13. En la página **Configure metrics**, mantenga la configuración por defecto y haga clic en **Next**

14. Revise la configuración en la página de resumen y haga clic en **Create web ACL**

⏱️ La creación de la Web ACL y la asociación al ALB pueden tardar 1-2 minutos.

### Verificar la asociación al ALB

15. En la lista de Web ACLs, haga clic en `waf-tribunal-{nombre-participante}`

16. Haga clic en la pestaña **Associated AWS resources** y confirme que el ALB de su pila aparece en la lista

17. Haga clic en la pestaña **Rules** y confirme que las 2 reglas administradas están activas:
    - `AWSManagedRulesSQLiRuleSet` con acción **Block**
    - `AWSManagedRulesCommonRuleSet` con acción **Block**

**✓ Verificación**: Confirme que:
- La Web ACL `waf-tribunal-{nombre-participante}` existe en AWS WAF
- Las reglas `AWSManagedRulesSQLiRuleSet` y `AWSManagedRulesCommonRuleSet` están activas con acción Block
- La Web ACL está asociada al Application Load Balancer de su pila
- El portal web sigue siendo accesible a través de la URL del ALB (el tráfico legítimo no se bloquea)

---

## Paso 3: Tratamiento 3 — S3 Object Lock (R-11, R-12)

> **¿Por qué este tratamiento es Prioridad 3?**
>
> Las resoluciones firmadas digitalmente por el Tribunal de Control Constitucional tienen valor jurídico vinculante. En la Parte 4, el apetito de riesgo del tribunal establece **cero tolerancia** en la integridad de estos documentos. R-11 (alteración de resoluciones firmadas) fue clasificado como **Inaceptable** porque la modificación o eliminación de una resolución firmada comprometería la validez jurídica de las decisiones del tribunal.
>
> **S3 Object Lock** en modo Compliance proporciona protección WORM (Write Once Read Many): una vez que un objeto está protegido, **nadie** puede eliminarlo ni sobrescribirlo durante el período de retención — ni siquiera el usuario root de la cuenta AWS.
>
> **Efecto sobre el riesgo**:
> - Reduce el impacto de R-11 a "Bajo" (las resoluciones firmadas no pueden ser alteradas ni eliminadas durante el período de retención)
> - Reduce la probabilidad de R-12 de "Posible" a "Poco probable" (Object Lock previene eliminación accidental o maliciosa)

### Configurar Object Lock en el bucket de resoluciones

1. Utilice la barra de búsqueda global (parte superior) y escriba `S3`. Haga clic en el servicio **S3** en los resultados

2. En la lista de buckets, localice el bucket de resoluciones de su pila (busque el nombre que contiene `resoluciones` y `{nombre-participante}`)

3. Haga clic en el nombre del bucket para abrirlo

4. Haga clic en la pestaña **Propiedades** (Properties)

5. Desplácese hasta la sección **Object Lock** y haga clic en **Editar** (Edit)

6. Configure la retención por defecto:
   - **Retención por defecto**: Active la opción **Habilitar** (Enable)
   - **Modo de retención por defecto**: Seleccione **Compliance**
   - **Período de retención por defecto**: Escriba `1` y seleccione **Días**

   > El modo **Compliance** es el más restrictivo: durante el período de retención, el objeto no puede ser eliminado ni sobrescrito por ningún usuario, incluyendo el usuario root. Para este laboratorio, usamos 1 día como demostración. En producción, el período sería de años.

7. Haga clic en **Guardar cambios** (Save changes)

### Verificar la inmutabilidad

8. Regrese a la pestaña **Objetos** (Objects) del bucket

9. Si hay objetos en el bucket (resoluciones de ejemplo), seleccione uno de ellos y observe:
   - En la pestaña **Propiedades** del objeto, la sección **Object Lock** muestra el modo Compliance y la fecha de retención

10. Intente eliminar el objeto seleccionado:
    - Seleccione el objeto y haga clic en **Eliminar** (Delete)
    - Escriba el texto de confirmación y haga clic en **Eliminar objetos**
    - Observe que la operación **falla** con un error de Object Lock — el objeto está protegido y no puede ser eliminado

    > Si el objeto no tiene retención individual (fue subido antes de configurar la retención por defecto), la eliminación podría crear un marcador de eliminación pero el objeto versionado permanece. Los nuevos objetos subidos después de configurar la retención por defecto sí tendrán protección completa.

**✓ Verificación**: Confirme que:
- El bucket de resoluciones tiene Object Lock configurado en modo **Compliance**
- El período de retención por defecto está establecido en 1 día
- Comprende que en modo Compliance, nadie puede eliminar ni sobrescribir objetos protegidos durante el período de retención
- Los nuevos objetos subidos al bucket heredarán automáticamente la protección de retención

---

## Paso 4: Tratamiento 4 — AWS Backup (R-07, R-12)

> **¿Por qué este tratamiento es Prioridad 4?**
>
> La instancia RDS del tribunal no tiene Multi-AZ habilitado y no cuenta con una política de backups verificada. En la Parte 4, R-07 (pérdida de datos por fallo de RDS) fue clasificado como **Requiere tratamiento** porque la pérdida de la base de datos significaría perder datos jurisdiccionales y PII de recurrentes sin posibilidad de recuperación.
>
> **AWS Backup** automatiza la creación de backups con políticas de retención definidas, asegurando que los datos sean recuperables ante cualquier escenario de pérdida.
>
> **Efecto sobre el riesgo**:
> - Reduce el impacto de R-07 de "Alto" a "Medio" (los datos son recuperables desde el backup)
> - Complementa el tratamiento de R-12 (backup adicional para sentencias históricas almacenadas en RDS)

### Crear un plan de backup

1. Utilice la barra de búsqueda global (parte superior) y escriba `AWS Backup`. Haga clic en el servicio **AWS Backup** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Planes de backup** (Backup plans)

3. Haga clic en el botón **Crear plan de backup** (Create backup plan)

4. Seleccione **Crear un plan nuevo** (Build a new plan):
   - **Nombre del plan de backup**: Escriba `backup-tribunal-{nombre-participante}`

5. En la sección **Configuración de la regla de backup** (Backup rule configuration):
   - **Nombre de la regla de backup**: Escriba `regla-diaria-rds`
   - **Almacén de backup** (Backup vault): Seleccione **Default** o cree uno nuevo si lo prefiere
   - **Frecuencia de backup**: Seleccione **Diario** (Daily)
   - **Período de retención**: Escriba `7` días

6. Haga clic en **Crear plan** (Create plan)

### Asignar recursos al plan

7. En la página del plan de backup recién creado, haga clic en **Asignar recursos** (Assign resources)

8. Configure la asignación de recursos:
   - **Nombre de la asignación de recursos**: Escriba `rds-tribunal-{nombre-participante}`
   - **Rol de IAM**: Seleccione **Rol predeterminado** (Default role)

9. En la sección **Asignar recursos** (Assign resources):
   - Seleccione **Incluir tipos de recursos específicos** (Include specific resource types)
   - **Tipo de recurso**: Seleccione **RDS**
   - **Nombre de la base de datos**: Seleccione la instancia RDS de su pila (busque el nombre que contiene `{nombre-participante}`)

10. Haga clic en **Asignar recursos** (Assign resources)

### Verificar el punto de recuperación

11. En el panel de navegación de la izquierda, haga clic en **Trabajos de backup** (Backup jobs)

⏱️ El primer backup puede tardar 10-15 minutos en completarse. Si no ve un trabajo de backup inmediatamente, es normal — el backup se ejecutará según la programación configurada.

12. Si desea iniciar un backup inmediato para verificar:
    - En el panel de navegación de la izquierda, haga clic en **Recursos protegidos** (Protected resources)
    - Localice la instancia RDS asignada
    - Haga clic en **Crear backup bajo demanda** (Create on-demand backup) si la opción está disponible
    - Seleccione el almacén de backup y haga clic en **Crear backup bajo demanda**

13. En el panel de navegación de la izquierda, haga clic en **Almacenes de backup** (Backup vaults) y luego en el almacén utilizado. Observe los puntos de recuperación disponibles.

**✓ Verificación**: Confirme que:
- El plan de backup `backup-tribunal-{nombre-participante}` existe en AWS Backup
- La regla de backup está configurada con frecuencia diaria y retención de 7 días
- La instancia RDS de su pila está asignada al plan de backup
- Comprende que AWS Backup automatiza la creación de backups y permite la recuperación ante pérdida de datos

---

## Paso 5: Mapeo con la Cloud Controls Matrix (CCM) v4

Después de implementar los 4 controles de tratamiento, el último paso es mapear cada servicio de AWS contra los dominios de la Cloud Controls Matrix (CCM) v4 de la Cloud Security Alliance (CSA).

> **¿Por qué mapear contra la CCM?**
>
> La CCM v4 es un marco de seguridad diseñado específicamente para entornos de nube. Define 197 controles organizados en 17 dominios y distingue la responsabilidad entre el proveedor de nube (CSP) y el cliente (CSC). Mapear los controles implementados contra la CCM permite:
> - Verificar que los controles cubren los dominios de seguridad relevantes
> - Identificar gaps de cobertura que requieren controles adicionales
> - Demostrar cumplimiento con marcos de seguridad reconocidos internacionalmente

1. Abra la [Referencia CCM](../materiales/referencia-ccm.md) y revise la **Tabla 2: Mapeo Servicio AWS → Dominio CCM → Riesgo Tratado**

2. Complete la siguiente tabla de mapeo con la información de la referencia CCM. Para cada servicio que implementó, identifique los dominios CCM que cubre y los riesgos que trata:

| Servicio AWS implementado | Dominios CCM que cubre | Riesgos que trata |
|---|---|---|
| AWS Secrets Manager | _____________ | _____________ |
| AWS WAF | _____________ | _____________ |
| S3 Object Lock | _____________ | _____________ |
| AWS Backup | _____________ | _____________ |

3. Revise la **Tabla 3: Dominios CCM sin Cobertura Actual** en la referencia CCM. Observe que existen dominios relevantes para la solución del tribunal que no tienen controles implementados actualmente:
   - **AIS** (Application & Interface Security): No se implementan pruebas de seguridad de la aplicación
   - **CCC** (Change Control and Configuration Management): No hay proceso formal de gestión de cambios
   - **CEK** (Cryptography, Encryption & Key Management): Las claves KMS no tienen política documentada
   - **SEF** (Security Incident Management): No hay plan de respuesta a incidentes
   - **GRC** (Governance, Risk Management and Compliance): Las políticas de seguridad no están formalizadas

   Estos gaps representan áreas de mejora para futuras iteraciones del plan de tratamiento de riesgos.

**✓ Verificación**: Confirme que:
- Completó la tabla de mapeo servicio → dominio CCM → riesgo tratado para los 4 servicios implementados
- Identificó los dominios CCM sin cobertura actual como gaps de seguridad
- Comprende que la CCM complementa los controles de ISO 27001 para entornos de nube

### Segunda dimensión de mapeo: ISO/IEC 27017:2015

Además del mapeo contra la CCM v4, los controles implementados pueden mapearse contra una segunda dimensión normativa: los controles CLD de ISO/IEC 27017:2015. Este estándar extiende ISO 27001/27002 con 7 controles específicos para entornos de nube que definen responsabilidades diferenciadas entre el proveedor de servicios en la nube (CSP) y el cliente (CSC). Mapear contra ISO 27017 permite verificar la cobertura de los controles desde la perspectiva de seguridad específica para la nube, complementando la visión más amplia de la CCM.

4. Abra la [Referencia ISO 27017](../materiales/referencia-iso27017.md) y revise la tabla de mapeo CLD_Control → Componentes de arquitectura → Escenarios de riesgo.

5. Complete la siguiente tabla de mapeo con la información de la referencia ISO 27017. Para cada servicio que implementó, identifique el control CLD de ISO 27017 que cubre y los riesgos que trata:

| Servicio AWS implementado | CLD_Control ISO 27017 | Riesgo tratado |
|---|---|---|
| AWS Secrets Manager | _____________ | _____________ |
| Amazon EventBridge + Amazon SNS | _____________ | _____________ |
| S3 Object Lock | _____________ | _____________ |

6. Revise los siguientes controles CLD que no tienen cobertura actual en la arquitectura del tribunal. Estos gaps representan áreas de mejora desde la perspectiva de ISO/IEC 27017:2015:

| CLD_Control | Gap identificado |
|---|---|
| CLD.6.3.1 | Ausencia de matriz RACI formal |
| CLD.8.1.5 | Ausencia de procedimiento de offboarding |
| CLD.9.5.2 | Ausencia de baselines de endurecimiento |
| CLD.13.1.4 | Ausencia de política de alineación de red |

**✓ Verificación**: Confirme que:
- Completó la tabla de mapeo servicio → CLD_Control ISO 27017 → riesgo tratado para los 3 servicios indicados
- Identificó los controles CLD sin cobertura actual como gaps de seguridad
- Comprende que ISO 27017 complementa la CCM proporcionando una segunda dimensión de mapeo normativo específica para la nube

---

Con los 4 controles de tratamiento implementados y los mapeos CCM e ISO 27017 completados, está listo para configurar la comunicación automática de riesgos en la [Parte 6](../parte-6-comunicacion-del-riesgo/README.md).

## Solución de Problemas

Si encuentra dificultades durante esta parte del laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM
- Errores de límites de cuota de AWS

## Limpieza

Al finalizar el laboratorio completo (Parte 7), deberá eliminar los recursos creados manualmente en esta parte (secreto de Secrets Manager, Web ACL de WAF, plan de AWS Backup) antes de eliminar la pila de CloudFormation. Consulte las instrucciones en la [Guía de Limpieza](../limpieza/README.md).
