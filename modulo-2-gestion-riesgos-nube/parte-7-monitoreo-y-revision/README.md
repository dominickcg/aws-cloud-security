# 🔄 Parte 7: Monitoreo y Revisión

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Revisar Hallazgos de Amenazas en Amazon GuardDuty](#paso-1-revisar-hallazgos-de-amenazas-en-amazon-guardduty)
- [Paso 2: Verificar el Pipeline Completo de Detección y Notificación](#paso-2-verificar-el-pipeline-completo-de-detección-y-notificación)
- [Paso 3: Cierre del Ciclo — Retroalimentación y Revisión Continua](#paso-3-cierre-del-ciclo--retroalimentación-y-revisión-continua)
- [Paso 4: Limpieza de Recursos Manuales](#paso-4-limpieza-de-recursos-manuales)
- [Paso 5: Eliminar la Pila de CloudFormation](#paso-5-eliminar-la-pila-de-cloudformation)
- [Solución de Problemas](#solución-de-problemas)

## Tiempo Estimado

~15 minutos

## Objetivos de Aprendizaje

Al completar esta parte, usted será capaz de:

- Revisar hallazgos de amenazas detectados por Amazon GuardDuty e identificar escenarios de riesgo relevantes
- Verificar que el pipeline completo de detección-notificación funciona de extremo a extremo
- Comprender cómo el ciclo de monitoreo se retroalimenta con la reevaluación de riesgos (Etapa 5 de ISO/IEC 27005:2022)
- Eliminar de forma ordenada todos los recursos del laboratorio

## Prerrequisitos

Antes de comenzar, asegúrese de contar con lo siguiente:

- Parte 6 completada: tópico SNS y regla de EventBridge configurados
- Suscripción de email a SNS en estado **Confirmada**
- Pila `cfn-tribunal-{nombre-participante}` en estado **CREATE_COMPLETE**
- Documento de etapa [etapa-5-monitoreo.md](./etapa-5-monitoreo.md) disponible para consulta

## Paso 0: Verificación de Región

Antes de revisar los hallazgos de monitoreo, confirme que está trabajando en la región correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. Los hallazgos de seguridad solo son visibles en la región donde se generaron. No intente solucionar este error por su cuenta.

---

> **Del tratamiento y la comunicación al monitoreo: cerrar el ciclo completo**
>
> En las partes anteriores, identificó riesgos, los analizó, evaluó, trató y configuró la comunicación automática. Ahora, en la Etapa 5 de ISO/IEC 27005:2022, verificará que el sistema de monitoreo continuo funciona: los servicios de seguridad detectan amenazas, Security Hub las consolida, EventBridge las enruta y SNS las notifica.
>
> Amazon GuardDuty es el servicio de detección de amenazas que cierra este ciclo. Analiza continuamente CloudTrail, VPC Flow Logs y DNS logs para identificar actividad maliciosa o no autorizada en su entorno.

## Paso 1: Revisar Hallazgos de Amenazas en Amazon GuardDuty

Amazon GuardDuty detecta amenazas en tiempo real analizando múltiples fuentes de datos. La plantilla del instructor generó hallazgos de ejemplo (sample findings) que simulan escenarios de amenazas reales.

### Navegar a GuardDuty

1. Utilice la barra de búsqueda global (parte superior) y escriba `GuardDuty`. Haga clic en el servicio **GuardDuty** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Hallazgos** (Findings)

3. Observe la lista de hallazgos generados. Estos son hallazgos de ejemplo (sample findings) que simulan amenazas reales. Identifique los siguientes escenarios relevantes para la solución del tribunal:

### Escenario 1: Acceso no autorizado a RDS

4. En la lista de hallazgos, busque hallazgos relacionados con RDS (puede usar el filtro de búsqueda escribiendo `RDS`). Observe hallazgos como:
   - **CredentialAccess:RDS/AnomalousBehavior** — Intento de acceso anómalo a la base de datos
   - **Discovery:RDS/MaliciousIPCaller** — Consultas a la base de datos desde una IP maliciosa conocida

   > En el contexto del tribunal, estos hallazgos representan intentos de acceso no autorizado a la base de datos jurisdiccional que contiene PII sensible de recurrentes. Corresponden a los riesgos R-05 (acceso no autorizado a RDS) y R-06 (exfiltración de datos personales).

### Escenario 2: Exfiltración de datos de S3

5. Busque hallazgos relacionados con S3 (filtre por `S3`). Observe hallazgos como:
   - **Exfiltration:S3/MaliciousIPCaller** — Acceso a objetos de S3 desde una IP maliciosa
   - **Discovery:S3/MaliciousIPCaller.Custom** — Enumeración de buckets desde una fuente sospechosa

   > Estos hallazgos representan intentos de exfiltración de documentos jurisdiccionales (resoluciones firmadas, sentencias históricas) y datos personales almacenados en S3. Corresponden a los riesgos R-09 (acceso no autorizado a S3) y R-10 (exfiltración de documentos).

### Escenario 3: Actividad anómala en EC2

6. Busque hallazgos relacionados con EC2 (filtre por `EC2`). Observe hallazgos como:
   - **UnauthorizedAccess:EC2/SSHBruteForce** — Intento de fuerza bruta por SSH
   - **Recon:EC2/PortProbeUnprotectedPort** — Escaneo de puertos en la instancia EC2
   - **CryptoCurrency:EC2/BitcoinTool.B!DNS** — Actividad de minería de criptomonedas

   > Estos hallazgos representan actividad maliciosa en las instancias EC2 del portal web. El intento de fuerza bruta por SSH es especialmente relevante porque los Security Groups del laboratorio tienen el puerto 22 abierto a 0.0.0.0/0 (vulnerabilidad intencional identificada en la Parte 2). Corresponden a los riesgos R-03 (compromiso de EC2) y R-04 (explotación de vulnerabilidades).

7. Haga clic en cualquier hallazgo para ver sus detalles. Observe:
   - La **severidad** asignada (CRITICAL, HIGH, MEDIUM, LOW)
   - El **recurso afectado** (instancia EC2, bucket S3, base de datos RDS)
   - La **descripción** del hallazgo y las **recomendaciones** de remediación

**✓ Verificación**: Confirme que:
- Puede ver hallazgos de ejemplo en Amazon GuardDuty
- Identificó hallazgos relacionados con los tres escenarios: acceso no autorizado a RDS, exfiltración de S3 y actividad anómala en EC2
- Comprende cómo cada hallazgo se relaciona con los escenarios de riesgo identificados en la Parte 2

---

## Paso 2: Verificar el Pipeline Completo de Detección y Notificación

Ahora verificará que el pipeline configurado en la Parte 6 funciona de extremo a extremo: GuardDuty detecta → Security Hub consolida → EventBridge enruta → SNS notifica.

### Verificar hallazgos en Security Hub

1. Utilice la barra de búsqueda global (parte superior) y escriba `Security Hub`. Haga clic en el servicio **Security Hub** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Hallazgos** (Findings)

3. Observe que los hallazgos de GuardDuty aparecen consolidados en Security Hub junto con los hallazgos de Config, Inspector y Macie que revisó en partes anteriores. Security Hub actúa como el punto central de consolidación.

4. Filtre los hallazgos por severidad:
   - Haga clic en **Agregar filtros** (Add filters)
   - Seleccione **Etiqueta de gravedad** (Severity label) y elija **CRITICAL**
   - Observe los hallazgos de severidad CRITICAL — estos son los que disparan la regla de EventBridge

### Verificar la notificación por email

5. Revise su bandeja de entrada de email. Si el pipeline está funcionando correctamente, debería haber recibido notificaciones de hallazgos de seguridad desde el tópico SNS `sns-seguridad-{nombre-participante}`

   > Los emails de notificación contienen el detalle del hallazgo en formato JSON, incluyendo el tipo de hallazgo, la severidad, el recurso afectado y la descripción. En un entorno de producción, se podría agregar una función Lambda entre EventBridge y SNS para formatear el mensaje de forma más legible.

⏱️ Las notificaciones por email pueden tardar algunos minutos en llegar después de que los hallazgos se propagan por el pipeline. Si no recibe emails inmediatamente, espere 5-10 minutos y verifique también la carpeta de spam.

6. Si no recibe notificaciones por email, verifique los siguientes puntos:
   - En **Amazon SNS**, confirme que la suscripción de email está en estado **Confirmada**
   - En **Amazon EventBridge**, confirme que la regla `regla-hallazgos-{nombre-participante}` está **Habilitada**
   - En **Security Hub**, confirme que existen hallazgos con severidad CRITICAL o HIGH

⚠️ Si después de verificar todos los puntos anteriores sigue sin recibir notificaciones, notifique al instructor. No intente modificar la configuración de los servicios de seguridad compartidos. No intente solucionar este error por su cuenta.

**✓ Verificación**: Confirme que:
- Los hallazgos de GuardDuty aparecen consolidados en Security Hub
- Security Hub muestra hallazgos de múltiples fuentes (GuardDuty, Config, Inspector, Macie)
- Comprende el flujo completo: **GuardDuty detecta** → **Security Hub consolida** → **EventBridge enruta** → **SNS notifica**
- Verificó la llegada de notificaciones por email (o comprende por qué podrían tardar)

---

## Paso 3: Cierre del Ciclo — Retroalimentación y Revisión Continua

Con el pipeline completo verificado, ha recorrido las 5 etapas del proceso de gestión de riesgos de ISO/IEC 27005:2022. Este último paso conecta el monitoreo con la reevaluación, cerrando el ciclo.

> **El ciclo de retroalimentación: del hallazgo a la revisión extraordinaria**
>
> El proceso de gestión de riesgos no es lineal — es un ciclo continuo. Cuando el monitoreo (Etapa 5) detecta un hallazgo significativo, se activa una **revisión extraordinaria** que vuelve a la Etapa 2 (Evaluación de Riesgos):
>
> ```
>             ┌──────────────┐
>             │   Etapa 1    │
>             │   Contexto   │
>             └──────┬───────┘
>                    │
>                    ▼
>             ┌──────────────┐
>             │   Etapa 2    │
>             │  Evaluación  │◀─── Revisión extraordinaria ─────┐
>             └──────┬───────┘                                  │
>                    │                                          │
>                    ▼                                          │
>             ┌──────────────┐                                  │
>             │   Etapa 3    │                                  │
>             │ Tratamiento  │                                  │
>             └──────┬───────┘                                  │
>                    │                                          │
>                    ▼                                          │
>             ┌──────────────┐                                  │
>             │   Etapa 4    │                                  │
>             │ Comunicación │                                  │
>             └──────┬───────┘                                  │
>                    │                                          │
>                    ▼                                          │
>             ┌──────────────┐                                  │
>             │   Etapa 5    │──── Nuevo hallazgo ──────────────┘
>             │  Monitoreo   │
>             └──────────────┘
> ```
>
> **Ejemplos de retroalimentación en el contexto del tribunal**:
>
> - Un hallazgo CRITICAL de GuardDuty (acceso no autorizado a RDS) dispara una revisión extraordinaria de los riesgos R-05 y R-06, evaluando si los controles implementados (Secrets Manager) son suficientes
> - Un nuevo CVE crítico detectado por Inspector en las instancias EC2 requiere reevaluar R-03 y R-04, potencialmente implementando controles adicionales
> - Un cambio no autorizado en los Security Groups detectado por Config requiere reevaluar R-18 y verificar que no se hayan abierto nuevos vectores de ataque
>
> **Periodicidad de revisión** (definida en la Etapa 1):
>
> - **Semestral**: revisión integral de los 24 escenarios de riesgo y verificación de efectividad de controles
> - **Anual**: revisión del contexto y criterios de riesgo (misión, arquitectura, apetito de riesgo)
> - **Ante cada evento disparador**: revisión extraordinaria de riesgos afectados
> - **Post-incidente**: análisis del incidente y reevaluación de riesgos relacionados
>
> La frecuencia semestral se justifica porque el tribunal maneja datos personales sensibles de las categorías más protegidas y documentos con valor jurídico vinculante.
>
> **Alineación con CLD.12.4.5 (Monitoring of Cloud Services) — ISO/IEC 27017:2015**
>
> El pipeline de detección y notificación implementado en este laboratorio — GuardDuty → Security Hub → EventBridge → SNS — constituye la implementación del lado CSC (Cloud Service Customer) del control CLD.12.4.5 de ISO/IEC 27017:2015. En este modelo de responsabilidad compartida, AWS como CSP (Cloud Service Provider) proporciona los hallazgos de seguridad a través de Amazon GuardDuty y los centraliza en AWS Security Hub, mientras que el tribunal como CSC configura el enrutamiento mediante Amazon EventBridge y la notificación mediante Amazon SNS para garantizar que los hallazgos sean analizados y respondidos oportunamente. Esta división refleja la obligación normativa de que el CSP provea capacidades de monitoreo y el CSC las integre en su proceso de gestión de riesgos.

---

## Paso 4: Limpieza de Recursos Manuales

Antes de eliminar la pila de CloudFormation, debe revertir los cambios manuales realizados durante el laboratorio. Estos recursos fueron creados fuera de CloudFormation y no se eliminarán automáticamente con la pila.

⚠️ Elimine únicamente los recursos que contengan su sufijo `{nombre-participante}`. No elimine recursos de otros participantes ni recursos compartidos del instructor.

### 4.1 Eliminar la regla de EventBridge

1. Utilice la barra de búsqueda global y escriba `EventBridge`. Haga clic en el servicio **Amazon EventBridge**

2. En el panel de navegación de la izquierda, haga clic en **Reglas** (Rules)

3. Seleccione la regla `regla-hallazgos-{nombre-participante}`

4. Haga clic en **Eliminar** (Delete) y confirme la eliminación

### 4.2 Eliminar el tópico SNS

5. Utilice la barra de búsqueda global y escriba `SNS`. Haga clic en el servicio **Simple Notification Service**

6. En el panel de navegación de la izquierda, haga clic en **Temas** (Topics)

7. Seleccione el tópico `sns-seguridad-{nombre-participante}`

8. Haga clic en **Eliminar** (Delete), escriba `eliminar` en el campo de confirmación y haga clic en **Eliminar**

### 4.3 Eliminar el plan de AWS Backup

9. Utilice la barra de búsqueda global y escriba `AWS Backup`. Haga clic en el servicio **AWS Backup**

10. En el panel de navegación de la izquierda, haga clic en **Planes de backup** (Backup plans)

11. Seleccione el plan `backup-tribunal-{nombre-participante}`

12. Haga clic en **Eliminar** (Delete) y confirme la eliminación

    > Si el plan tiene recursos asignados, primero elimine la asignación de recursos y luego elimine el plan.

### 4.4 Eliminar la Web ACL de AWS WAF

13. Utilice la barra de búsqueda global y escriba `WAF`. Haga clic en el servicio **WAF & Shield**

14. En el panel de navegación de la izquierda, haga clic en **Web ACLs**

15. Seleccione la Web ACL `waf-tribunal-{nombre-participante}`

16. Primero, desasocie el ALB:
    - Haga clic en la pestaña **Associated AWS resources**
    - Seleccione el ALB asociado y haga clic en **Disassociate**

17. Regrese a la lista de Web ACLs, seleccione `waf-tribunal-{nombre-participante}` y haga clic en **Delete**

18. Confirme la eliminación escribiendo el nombre de la Web ACL y haga clic en **Delete**

### 4.5 Eliminar el secreto de AWS Secrets Manager

19. Utilice la barra de búsqueda global y escriba `Secrets Manager`. Haga clic en el servicio **Secrets Manager**

20. Seleccione el secreto `secreto-rds-{nombre-participante}`

21. Haga clic en **Acciones** (Actions) > **Eliminar secreto** (Delete secret)

22. En la ventana de confirmación:
    - **Período de espera** (Waiting period): Seleccione el mínimo disponible (7 días)
    - Haga clic en **Programar eliminación** (Schedule deletion)

    > Secrets Manager no permite la eliminación inmediata de secretos. El secreto se marcará para eliminación después del período de espera. Esto no afecta la eliminación de la pila de CloudFormation.

**✓ Verificación**: Confirme que eliminó los siguientes recursos manuales:
- Regla de EventBridge `regla-hallazgos-{nombre-participante}`
- Tópico SNS `sns-seguridad-{nombre-participante}`
- Plan de AWS Backup `backup-tribunal-{nombre-participante}`
- Web ACL de WAF `waf-tribunal-{nombre-participante}`
- Secreto de Secrets Manager `secreto-rds-{nombre-participante}` (programado para eliminación)

---

## Paso 5: Eliminar la Pila de CloudFormation

Con los recursos manuales eliminados, proceda a eliminar la pila de CloudFormation que contiene toda la infraestructura del laboratorio.

⚠️ **Elimine únicamente la pila que contenga su sufijo `{nombre-participante}`**. No elimine la pila del instructor (`cfn-instructor-*`) ni pilas de otros participantes. Si no está seguro de cuál es su pila, consulte al instructor antes de proceder.

### Eliminar la pila

1. Utilice la barra de búsqueda global y escriba `CloudFormation`. Haga clic en el servicio **CloudFormation**

2. En la lista de pilas, localice la pila `cfn-tribunal-{nombre-participante}`

3. Seleccione la pila haciendo clic en el botón de radio junto a su nombre

4. Haga clic en el botón **Eliminar** (Delete)

5. En la ventana de confirmación, haga clic en **Eliminar** (Delete) para confirmar

⏱️ La eliminación de la pila puede tardar 10-15 minutos. CloudFormation eliminará todos los recursos en orden inverso al de creación. El Custom Resource vaciará automáticamente los buckets S3 antes de eliminarlos.

6. Observe el progreso de la eliminación:
   - El estado de la pila cambiará a **DELETE_IN_PROGRESS**
   - Puede hacer clic en la pila y en la pestaña **Eventos** para ver el progreso detallado de la eliminación de cada recurso

7. Espere hasta que la pila desaparezca de la lista o muestre el estado **DELETE_COMPLETE**

   > Para ver pilas eliminadas, active el filtro **Eliminadas** (Deleted) en la lista de pilas.

⚠️ Si la eliminación falla y la pila queda en estado **DELETE_FAILED**, notifique al instructor de inmediato. No intente solucionar el error por su cuenta ni intente eliminar recursos individuales manualmente.

**✓ Verificación**: Confirme que:
- La pila `cfn-tribunal-{nombre-participante}` alcanzó el estado **DELETE_COMPLETE**
- La pila ya no aparece en la lista de pilas activas
- No eliminó pilas de otros participantes ni la pila del instructor

---

Ha completado el Laboratorio 2: Gestión de Riesgos en la Nube con ISO/IEC 27005:2022. Durante este laboratorio, recorrió las 5 etapas del proceso de gestión de riesgos interactuando con servicios reales de AWS, desde el establecimiento del contexto hasta el monitoreo continuo, implementando controles de seguridad y configurando la comunicación automática de hallazgos.

## Solución de Problemas

Si encuentra dificultades durante esta parte del laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM
- Errores de límites de cuota de AWS
- Pila en estado DELETE_FAILED
