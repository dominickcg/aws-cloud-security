# 📡 Parte 6: Comunicación del Riesgo

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Crear el Tópico SNS de Seguridad](#paso-1-crear-el-tópico-sns-de-seguridad)
- [Paso 2: Crear la Regla de EventBridge](#paso-2-crear-la-regla-de-eventbridge)
- [Paso 3: Comprender el Pipeline de Comunicación Automática](#paso-3-comprender-el-pipeline-de-comunicación-automática)
- [Solución de Problemas](#solución-de-problemas)

## Tiempo Estimado

~10 minutos

## Objetivos de Aprendizaje

Al completar esta parte, usted será capaz de:

- Configurar un canal de notificación automática de hallazgos de seguridad mediante Amazon SNS
- Crear una regla en Amazon EventBridge que filtre hallazgos de Security Hub por severidad y los enrute a SNS
- Comprender cómo el pipeline hallazgo → EventBridge → SNS → email implementa la comunicación automática del riesgo según la Etapa 4 de ISO/IEC 27005:2022

## Prerrequisitos

Antes de comenzar, asegúrese de contar con lo siguiente:

- Parte 5 completada: controles de tratamiento implementados y mapeo CCM realizado
- Pila `cfn-tribunal-{nombre-participante}` en estado **CREATE_COMPLETE**
- Documento de etapa [etapa-4-comunicacion.md](./etapa-4-comunicacion.md) disponible para consulta
- Una dirección de email accesible para recibir notificaciones de prueba

## Paso 0: Verificación de Región

Antes de configurar la comunicación automática, confirme que está trabajando en la región correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. Los recursos de comunicación deben crearse en la misma región que la infraestructura del tribunal. No intente solucionar este error por su cuenta.

---

> **Del tratamiento a la comunicación: cerrar el circuito con las partes interesadas**
>
> En la Parte 5, implementó controles de seguridad para tratar los riesgos priorizados. Sin embargo, la gestión de riesgos no termina con la implementación de controles. La Etapa 4 de ISO/IEC 27005:2022 establece que la comunicación del riesgo es una actividad **transversal** que debe asegurar que las partes interesadas reciban información oportuna sobre los hallazgos de seguridad.
>
> En esta parte, configurará un pipeline de notificación automática que conecta la detección de hallazgos de seguridad con la notificación por email al propietario de riesgo (Jefe de la Oficina de TI). Este pipeline utiliza Amazon EventBridge como bus de eventos y Amazon SNS como canal de notificación.

## Paso 1: Crear el Tópico SNS de Seguridad

Amazon SNS (Simple Notification Service) es el canal de notificación que entregará los hallazgos de seguridad por email. En el contexto del tribunal, este tópico simula la notificación al Jefe de la Oficina de TI como propietario de riesgo.

### Crear el tópico

1. Utilice la barra de búsqueda global (parte superior) y escriba `SNS`. Haga clic en el servicio **Simple Notification Service** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Temas** (Topics)

3. Haga clic en el botón naranja **Crear tema** (Create topic)

4. En la página **Crear tema**:
   - **Tipo**: Seleccione **Estándar** (Standard)
   - **Nombre**: Escriba `sns-seguridad-{nombre-participante}`
   - **Nombre para mostrar** (Display name): Escriba `Seguridad Tribunal`

5. Deje las demás opciones con sus valores por defecto y haga clic en **Crear tema** (Create topic)

### Suscribir su email

6. En la página del tópico recién creado, haga clic en el botón naranja **Crear suscripción** (Create subscription)

7. Configure la suscripción:
   - **Protocolo**: Seleccione **Email**
   - **Punto de enlace** (Endpoint): Escriba su dirección de email

8. Haga clic en **Crear suscripción** (Create subscription)

9. Revise su bandeja de entrada de email (incluyendo la carpeta de spam). Recibirá un email de **AWS Notifications** con el asunto "AWS Notification - Subscription Confirmation"

10. Abra el email y haga clic en el enlace **Confirm subscription** para confirmar la suscripción

⏱️ El email de confirmación puede tardar 1-2 minutos en llegar. Si no lo recibe, verifique la carpeta de spam o correo no deseado.

11. Regrese a la consola de SNS y actualice la página. En la sección **Suscripciones** del tópico, confirme que el estado de la suscripción cambió a **Confirmada** (Confirmed)

**✓ Verificación**: Confirme que:
- El tópico `sns-seguridad-{nombre-participante}` existe en Amazon SNS
- La suscripción de email está en estado **Confirmada**
- Recibió y confirmó el email de suscripción de AWS Notifications

---

## Paso 2: Crear la Regla de EventBridge

Amazon EventBridge actúa como el bus de eventos central que conecta los servicios de seguridad de AWS con los canales de notificación. La regla que creará filtra los hallazgos de Security Hub con severidad CRITICAL o HIGH y los enruta al tópico SNS.

### Crear la regla

1. Utilice la barra de búsqueda global (parte superior) y escriba `EventBridge`. Haga clic en el servicio **Amazon EventBridge** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Reglas** (Rules)

   > **Nota**: Amazon EventBridge puede mostrar una nueva experiencia visual de consola. Si ve la nueva interfaz con un canvas de diseño visual, puede cambiar al flujo clásico o seguir los pasos equivalentes: en la pestaña **Events**, busque **Security Hub** y arrastre el evento al canvas, luego configure el filtro y el destino SNS. Los pasos a continuación describen el flujo clásico del asistente.

3. Asegúrese de que el bus de eventos seleccionado sea **default** y haga clic en el botón **Crear regla** (Create rule)

4. En la página **Definir detalle de la regla** (Define rule detail):
   - **Nombre**: Escriba `regla-hallazgos-{nombre-participante}`
   - **Descripción**: Escriba `Enruta hallazgos CRITICAL/HIGH de Security Hub a SNS`
   - **Bus de eventos**: Confirme que dice **default**
   - **Tipo de regla**: Seleccione **Regla con un patrón de eventos** (Rule with an event pattern)

5. Haga clic en **Siguiente** (Next)

### Configurar el patrón de eventos

6. En la página **Crear patrón de eventos** (Build event pattern):
   - **Origen del evento** (Event source): Seleccione **Eventos de AWS o eventos de socios de EventBridge** (AWS events or EventBridge partner events)

7. En la sección **Patrón de eventos** (Event pattern):
   - **Origen del evento** (Event source): Seleccione **Servicios de AWS** (AWS services)
   - **Servicio de AWS** (AWS service): Seleccione **Security Hub**
   - **Tipo de evento** (Event type): Seleccione **Findings Imported V2**

8. Haga clic en **Editar patrón** (Edit pattern) para personalizar el filtro de severidad. Reemplace el contenido con el siguiente patrón JSON:

```json
{
  "source": ["aws.securityhub"],
  "detail-type": ["Findings Imported V2"],
  "detail": {
    "findings": {
      "Severity": {
        "Label": ["CRITICAL", "HIGH"]
      }
    }
  }
}
```

   > Este patrón utiliza el formato de eventos V2 de Security Hub basado en OCSF (Open Cybersecurity Schema Framework). Filtra únicamente los hallazgos con severidad CRITICAL o HIGH. Los hallazgos de severidad MEDIUM y LOW no generarán notificaciones, alineándose con el plan de comunicación de la Etapa 4 donde solo los hallazgos críticos y altos requieren notificación inmediata al propietario de riesgo.

9. Haga clic en **Siguiente** (Next)

### Configurar el destino

10. En la página **Seleccionar destinos** (Select targets):
    - **Tipo de destino** (Target type): Seleccione **Servicio de AWS** (AWS service)
    - **Seleccionar un destino** (Select a target): Seleccione **Tema de SNS** (SNS topic)
    - **Tema** (Topic): Seleccione `sns-seguridad-{nombre-participante}` de la lista desplegable

11. Haga clic en **Siguiente** (Next)

12. En la página **Configurar etiquetas** (Configure tags), haga clic en **Siguiente** (Next) sin agregar etiquetas

13. Revise la configuración en la página de resumen y haga clic en **Crear regla** (Create rule)

### Verificar la regla

14. En la lista de reglas, localice `regla-hallazgos-{nombre-participante}` y confirme que:
    - El **Estado** es **Habilitada** (Enabled)
    - El **Bus de eventos** es **default**

**✓ Verificación**: Confirme que:
- La regla `regla-hallazgos-{nombre-participante}` existe en Amazon EventBridge
- La regla está en estado **Habilitada**
- El patrón de eventos filtra hallazgos de Security Hub con severidad CRITICAL o HIGH
- El destino de la regla es el tópico SNS `sns-seguridad-{nombre-participante}`

---

## Paso 3: Comprender el Pipeline de Comunicación Automática

Con el tópico SNS y la regla de EventBridge configurados, el pipeline de comunicación automática del riesgo está completo. Revise cómo funciona el flujo de extremo a extremo:

```
Detección                    Enrutamiento              Notificación
┌─────────────┐             ┌──────────────┐          ┌─────────────┐
│ GuardDuty   │──────┐      │              │          │             │
│ Inspector   │──────┤      │  EventBridge │────────▶ │  SNS Topic  │────▶ Email
│ Macie       │──────┼─────▶│  (regla de   │          │  (seguridad)│
│ Config      │──────┤      │   filtrado)  │          │             │
│ Security Hub│──────┘      │              │          │             │
└─────────────┘             └──────────────┘          └─────────────┘
```

**Flujo del pipeline**:

1. Los servicios de seguridad de AWS (GuardDuty, Inspector, Macie, Config) detectan hallazgos y los envían a **Security Hub**
2. Security Hub consolida y normaliza los hallazgos, asignando una severidad estandarizada (CRITICAL, HIGH, MEDIUM, LOW, INFORMATIONAL)
3. Cada hallazgo importado en Security Hub genera un evento en **EventBridge** en el bus de eventos default
4. La regla `regla-hallazgos-{nombre-participante}` filtra los eventos que coinciden con severidad CRITICAL o HIGH
5. EventBridge enruta los eventos filtrados al tópico **SNS** `sns-seguridad-{nombre-participante}`
6. SNS envía la notificación por **email** al propietario de riesgo (su dirección de email suscrita)

> **Conexión con ISO/IEC 27005:2022 — Etapa 4: Comunicación y Consulta del Riesgo**
>
> Este pipeline implementa la comunicación automática del riesgo definida en la Etapa 4 del proceso de gestión de riesgos. Según el plan de comunicación documentado en [etapa-4-comunicacion.md](./etapa-4-comunicacion.md):
>
> - Los hallazgos **CRITICAL** requieren respuesta inmediata del Jefe de TI y posible escalamiento al Pleno del Tribunal
> - Los hallazgos **HIGH** requieren evaluación y tratamiento prioritario por el Jefe de TI
> - La notificación automática elimina la dependencia de revisiones manuales periódicas para hallazgos urgentes
>
> En la Parte 7, verificará que este pipeline funciona de extremo a extremo cuando GuardDuty detecte amenazas y los hallazgos se propaguen hasta su bandeja de email.

---

Con el pipeline de comunicación automática configurado, está listo para verificar el ciclo completo de monitoreo y revisión en la [Parte 7](../parte-7-monitoreo-y-revision/README.md).

## Solución de Problemas

Si encuentra dificultades durante esta parte del laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM
- Errores de límites de cuota de AWS

## Limpieza

Al finalizar el laboratorio completo (Parte 7), deberá eliminar los recursos creados manualmente en esta parte (tópico SNS y regla de EventBridge) antes de eliminar la pila de CloudFormation. Consulte las instrucciones en la [Guía de Limpieza](../limpieza/README.md).
