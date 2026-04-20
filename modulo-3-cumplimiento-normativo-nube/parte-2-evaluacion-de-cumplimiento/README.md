# 📊 Parte 2: Evaluación de Cumplimiento

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Habilitar AWS Security Hub](#paso-1-habilitar-aws-security-hub)
- [Paso 2: Crear Evaluación en AWS Audit Manager](#paso-2-crear-evaluación-en-aws-audit-manager)
- [Paso 3: Clasificar Hallazgos con Terminología ISO](#paso-3-clasificar-hallazgos-con-terminología-iso)
- [Solución de Problemas](#solución-de-problemas)
- [Siguiente Parte](#siguiente-parte)

## Tiempo Estimado

~20 minutos (sin contar el tiempo de generación de hallazgos en Security Hub ni la recopilación inicial de evidencia en Audit Manager)

## Objetivos de Aprendizaje

Al completar esta parte, usted será capaz de:

- Habilitar AWS Security Hub con el estándar de mejores prácticas de seguridad fundamentales de AWS (FSBP)
- Crear una evaluación de auditoría en AWS Audit Manager con un marco de seguridad en la nube
- Clasificar hallazgos usando terminología ISO de auditoría: conformidades, no conformidades y observaciones

## Prerrequisitos

Antes de comenzar, asegúrese de haber completado la [Parte 1: Marco de Auditoría](../parte-1-marco-de-auditoria/README.md). Específicamente, debe contar con:

- La pila de CloudFormation `cfn-cumplimiento-{nombre-participante}` en estado **CREATE_COMPLETE**
- Las tres reglas de AWS Config configuradas y en estado de evaluación
- El trail de CloudTrail `trail-cumplimiento-{nombre-participante}` activo y registrando eventos

## Paso 0: Verificación de Región

Antes de continuar, confirme que está trabajando en la región de AWS correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. Crear recursos en la región incorrecta puede generar confusión y dificultar la limpieza posterior. No intente solucionar este error por su cuenta.

## Paso 1: Habilitar AWS Security Hub

### Contexto Normativo

Los **Lineamientos para el uso de Servicios en la Nube para entidades de la Administración Pública del Estado Peruano** (Lineamientos SeGDi) reconocen que la **NTP-ISO/IEC 27001** puede no cubrir completamente todos los requerimientos de seguridad nacionales. En estos casos, se requiere implementar un nivel de seguridad elevado que complemente los controles del estándar nacional. AWS Security Hub permite evaluar la infraestructura contra un conjunto amplio de mejores prácticas de seguridad que van más allá de los controles básicos de ISO 27001, proporcionando una evaluación integral que satisface la necesidad de seguridad elevada establecida por los Lineamientos SeGDi.

### Instrucciones

En este paso, habilitará AWS Security Hub con el estándar "AWS Foundational Security Best Practices" (FSBP) para ejecutar una evaluación automatizada de seguridad sobre los recursos de la cuenta.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Security Hub`. Haga clic en el servicio **Security Hub** en los resultados

2. Si es la primera vez que accede a Security Hub en esta cuenta/región, verá la página de bienvenida. Haga clic en el botón **Ir a Security Hub**

3. En la página de configuración inicial de Security Hub:
   - Revise los estándares de seguridad disponibles
   - Asegúrese de que el estándar **Prácticas recomendadas de seguridad fundamentales de AWS** (AWS Foundational Security Best Practices v1.0.0) esté seleccionado con la casilla marcada
   - Puede desmarcar otros estándares que no sean necesarios para este laboratorio (por ejemplo, CIS AWS Foundations Benchmark)
   - Haga clic en el botón **Habilitar Security Hub**

4. Una vez habilitado, Security Hub mostrará el panel principal (Dashboard). En el panel de navegación de la izquierda, haga clic en **Estándares de seguridad** (Security standards)

5. Verifique que el estándar **Prácticas recomendadas de seguridad fundamentales de AWS** aparece con el estado **Habilitado**

⏱️ **Nota**: Security Hub puede tardar 15-30 minutos en generar los primeros hallazgos de seguridad. Los controles necesitan tiempo para evaluar los recursos de la cuenta. Mientras espera, puede continuar con el Paso 2 para configurar AWS Audit Manager.

**✓ Verificación**: Confirme que:
- AWS Security Hub está habilitado en la cuenta/región
- El estándar **Prácticas recomendadas de seguridad fundamentales de AWS** (FSBP) está activo
- La página de estándares de seguridad muestra el estándar en estado **Habilitado**

⚠️ Si recibe un error de permisos al intentar habilitar Security Hub, o si el servicio no está disponible en su región, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 2: Crear Evaluación en AWS Audit Manager

### Contexto Normativo

Los **Lineamientos SeGDi** establecen que las entidades públicas deben **implementar controles de seguridad**, **demostrar cumplimiento** de manera continua y mantener un **monitoreo permanente** del estado de seguridad de su infraestructura en la nube. AWS Audit Manager permite automatizar la recopilación de evidencia de cumplimiento, facilitando la demostración continua ante auditorías internas y externas, incluyendo las realizadas por la Autoridad Nacional de Protección de Datos Personales (ANPD).

### Instrucciones

En este paso, creará una evaluación en AWS Audit Manager que recopilará automáticamente evidencia de cumplimiento de los recursos de la cuenta.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Audit Manager`. Haga clic en el servicio **AWS Audit Manager** en los resultados

2. Si es la primera vez que accede a Audit Manager en esta cuenta/región, verá la página de configuración inicial:
   - Haga clic en el botón **Configurar AWS Audit Manager**
   - En la página de configuración, mantenga las opciones predeterminadas para la ubicación de almacenamiento de evidencia
   - Haga clic en **Completar configuración**

3. Una vez configurado Audit Manager, en el panel de navegación de la izquierda, haga clic en **Evaluaciones** (Assessments)

4. Haga clic en el botón **Crear evaluación**

5. En la página **Especificar detalles de la evaluación**:
   - **Nombre de la evaluación**: `evaluacion-cumplimiento-{nombre-participante}`
   - **Descripción** (opcional): `Evaluación de cumplimiento normativo para auditoría de seguridad en la nube`

6. En la sección **Marco** (Framework), seleccione un marco de seguridad disponible. Busque y seleccione uno de los siguientes marcos disponibles:
   - **AWS Control Tower Guardrails** (si está disponible)
   - O cualquier otro marco de seguridad en la nube disponible en la lista (por ejemplo, **AWS License Manager** o un marco personalizado si el instructor lo ha configurado)

7. Haga clic en **Siguiente**

8. En la página **Especificar cuentas de AWS**, mantenga la cuenta actual seleccionada y haga clic en **Siguiente**

9. En la página **Especificar propietarios de auditoría**, seleccione el usuario o rol actual como propietario de la auditoría. Esto determina quién puede revisar y gestionar la evidencia recopilada. Haga clic en **Siguiente**

10. En la página **Revisar y crear**, verifique la configuración y haga clic en **Crear evaluación**

⏱️ **Nota**: Audit Manager puede tardar varios minutos en iniciar la recopilación de evidencia. La primera evidencia puede no estar disponible hasta que los servicios de AWS completen sus evaluaciones iniciales.

**✓ Verificación**: Confirme que:
- La evaluación `evaluacion-cumplimiento-{nombre-participante}` aparece en la lista de evaluaciones
- El estado de la evaluación es **Activa**
- La recopilación de evidencia ha sido iniciada

⚠️ Si recibe un error de permisos al configurar Audit Manager o al crear la evaluación, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 3: Clasificar Hallazgos con Terminología ISO

### Terminología ISO de Auditoría

En una auditoría de cumplimiento normativo, los hallazgos se clasifican utilizando la terminología estándar de ISO:

- **Conformidad**: Recurso que cumple con el control normativo evaluado. El recurso satisface los requerimientos de seguridad establecidos por la normativa aplicable.

- **No Conformidad**: Recurso que no cumple con el control normativo evaluado. Representa un incumplimiento que requiere acción correctiva (remediación) para alcanzar el estado de conformidad.

- **Observación**: Hallazgo que no es una no conformidad pero representa una oportunidad de mejora. El recurso no viola directamente un control normativo, pero su configuración podría fortalecerse para mejorar la postura de seguridad.

### Instrucciones

En este paso, revisará los hallazgos de AWS Config (configurados en la Parte 1) y los clasificará utilizando la terminología ISO de auditoría. Si Security Hub ya ha generado hallazgos, también puede utilizarlos como referencia complementaria.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Config`. Haga clic en el servicio **AWS Config** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Reglas**

3. Revise el estado de cada regla y los recursos evaluados. Haga clic en el nombre de cada regla para ver los recursos conformes y no conformes

4. Con base en los resultados de las reglas de AWS Config, clasifique los hallazgos de la siguiente manera:

#### Conformidades

| Control Normativo | Recurso | Evidencia |
|-------------------|---------|-----------|
| Art. 5.6 Ley 29733 — Mecanismos de comunicación de violaciones | Trail `trail-cumplimiento-{nombre-participante}` | CloudTrail activo y registrando eventos |

#### No Conformidades

| Control Normativo | Recurso | Severidad | Hallazgo |
|-------------------|---------|-----------|----------|
| Lineamientos SeGDi — Cifrado con claves gestionadas (KMS) | Bucket `datos-personales-{nombre-participante}` | Alta | Cifrado con SSE-S3 (claves de AWS) en lugar de KMS (claves gestionadas por la entidad) |
| Art. 5.5 Ley 29733 — Protección contra acceso no autorizado | Bucket `datos-personales-{nombre-participante}` | Alta | Sin Block Public Access habilitado |
| Art. 5.5 Ley 29733 — Protección contra acceso no autorizado | Bucket `documentos-entidad-{nombre-participante}` | Alta | Sin Block Public Access habilitado |

#### Observaciones

| Hallazgo | Recurso | Recomendación |
|----------|---------|---------------|
| Lineamientos SeGDi — Gestión de identidad y control de acceso | Usuario `auditor-{nombre-participante}` | MFA no habilitado. Se detecta como no conforme pero no se remediará en este laboratorio. Se recomienda habilitar MFA como mejora de seguridad. |

5. Anote esta clasificación. La utilizará en la Parte 3 para priorizar las acciones de remediación y en la Parte 4 para completar el informe de auditoría.

**✓ Verificación**: Confirme que ha clasificado los hallazgos correctamente:
- **1 Conformidad**: Trail de CloudTrail activo
- **3 No Conformidades**: Bucket sin cifrado KMS, y dos buckets sin Block Public Access
- **1 Observación**: Usuario IAM sin MFA (detectado pero no se remediará en este laboratorio)

## Solución de Problemas

Si encuentra dificultades durante esta parte del laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM al habilitar Security Hub o Audit Manager
- Security Hub no disponible en la región
- Audit Manager no permite crear evaluaciones
- Errores de límites de cuota de AWS

## Siguiente Parte

Con la evaluación de cumplimiento completada y los hallazgos clasificados, está listo para ejecutar las acciones de remediación en la [Parte 3: Remediación y Evidencia](../parte-3-remediacion-y-evidencia/README.md).
