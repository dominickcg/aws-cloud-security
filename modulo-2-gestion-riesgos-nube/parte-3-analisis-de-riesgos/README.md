# 📊 Parte 3: Análisis de Riesgos

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Revisar Hallazgos Consolidados en AWS Security Hub](#paso-1-revisar-hallazgos-consolidados-en-aws-security-hub)
- [Paso 2: Asignar Niveles de Probabilidad e Impacto](#paso-2-asignar-niveles-de-probabilidad-e-impacto)
- [Paso 3: Completar la Tabla de Análisis de Riesgos](#paso-3-completar-la-tabla-de-análisis-de-riesgos)
- [Solución de Problemas](#solución-de-problemas)

## Tiempo Estimado

~15 minutos

## Objetivos de Aprendizaje

Al completar esta parte, usted será capaz de:

- Utilizar AWS Security Hub para revisar hallazgos consolidados de múltiples servicios de seguridad y evaluar la postura de seguridad contra el estándar AWS Foundational Security Best Practices (FSBP)
- Aplicar las matrices de probabilidad e impacto para asignar niveles de riesgo a escenarios específicos
- Determinar el nivel de riesgo resultante combinando probabilidad e impacto según la metodología definida en la Etapa 1

## Prerrequisitos

Antes de comenzar, asegúrese de contar con lo siguiente:

- Parte 2 completada: hallazgos identificados en AWS Config, Amazon Inspector y Amazon Macie
- Documento de etapa [etapa-2-2-analisis.md](./etapa-2-2-analisis.md) disponible para consulta
- Materiales de referencia disponibles:
  - [Matriz de Probabilidad](../materiales/matriz-probabilidad.md)
  - [Matriz de Impacto](../materiales/matriz-impacto.md)

## Paso 0: Verificación de Región

Antes de navegar a AWS Security Hub, confirme que está trabajando en la región correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. AWS Security Hub muestra hallazgos específicos de la región seleccionada. No intente solucionar este error por su cuenta.

---

> **Del inventario de vulnerabilidades al análisis de riesgos**
>
> En la Parte 2, identificó vulnerabilidades reales utilizando AWS Config, Amazon Inspector y Amazon Macie. Ahora, en la Etapa 2.2 del proceso de ISO/IEC 27005:2022, asignará a cada escenario de riesgo un nivel de **probabilidad** (qué tan probable es que ocurra) y un nivel de **impacto** (qué tan grave sería si ocurre).
>
> AWS Security Hub consolida los hallazgos de todos los servicios de seguridad en un solo panel, proporcionando puntuaciones de severidad y un security score que sirven como insumo cuantitativo para el análisis.

## Paso 1: Revisar Hallazgos Consolidados en AWS Security Hub

AWS Security Hub centraliza y correlaciona hallazgos de AWS Config, Amazon Inspector, Amazon Macie y Amazon GuardDuty en un solo dashboard. También ejecuta verificaciones automáticas contra el estándar AWS Foundational Security Best Practices (FSBP).

1. Utilice la barra de búsqueda global (parte superior) y escriba `Security Hub`. Haga clic en el servicio **Security Hub** en los resultados

2. En la página principal de Security Hub, observe el **Resumen** (Summary):
   - **Hallazgos por severidad**: Distribución de hallazgos en categorías CRITICAL, HIGH, MEDIUM y LOW
   - **Hallazgos por proveedor**: Origen de los hallazgos (Config, Inspector, Macie, GuardDuty)
   - **Tendencia de hallazgos**: Evolución en el tiempo

3. En el panel de navegación de la izquierda, haga clic en **Estándares de seguridad** (Security standards)

4. Localice el estándar **AWS Foundational Security Best Practices v1.0.0** y observe:
   - **Security score**: Porcentaje de controles que pasan la verificación. Un score bajo indica múltiples configuraciones inseguras en la cuenta
   - Haga clic en el nombre del estándar para ver el detalle de los controles

5. En la lista de controles, identifique los que están en estado **Fallido** (Failed). Estos controles fallidos corresponden a las vulnerabilidades que identificó en la Parte 2:
   - Controles de RDS: cifrado en reposo, Multi-AZ
   - Controles de S3: Block Public Access, cifrado
   - Controles de EC2: Security Groups con puertos restringidos
   - Controles de CloudWatch: alarmas configuradas

6. Regrese al panel de navegación de la izquierda y haga clic en **Hallazgos** (Findings)

7. Revise los hallazgos consolidados. Observe cómo Security Hub unifica los hallazgos de diferentes servicios:
   - Hallazgos de **AWS Config**: Recursos no conformes con reglas de configuración
   - Hallazgos de **Amazon Inspector**: Vulnerabilidades de software (CVEs) en EC2 y Lambda
   - Hallazgos de **Amazon Macie**: Datos sensibles detectados en S3
   - Hallazgos de **Amazon GuardDuty**: Amenazas detectadas (sample findings)

8. Filtre los hallazgos por severidad seleccionando **CRITICAL** para ver los hallazgos más graves. Observe la puntuación de severidad asignada a cada hallazgo — estas puntuaciones servirán como referencia para el análisis de probabilidad e impacto

**✓ Verificación**: Confirme que:
- AWS Security Hub muestra hallazgos consolidados de múltiples servicios (Config, Inspector, Macie, GuardDuty)
- El security score del estándar FSBP refleja las vulnerabilidades intencionales de la arquitectura del tribunal
- Identificó controles fallidos que corresponden a las vulnerabilidades encontradas en la Parte 2

⚠️ Si AWS Security Hub no muestra hallazgos o el estándar FSBP no aparece, notifique al instructor de inmediato. AWS Security Hub es un servicio compartido habilitado por el instructor. No intente solucionar este error por su cuenta.

## Paso 2: Asignar Niveles de Probabilidad e Impacto

Con la evidencia de Security Hub y los hallazgos de la Parte 2, ahora asignará niveles de probabilidad e impacto a 4 escenarios de riesgo clave utilizando las matrices de referencia.

1. Abra los materiales de referencia que utilizará en este paso:
   - [Matriz de Probabilidad](../materiales/matriz-probabilidad.md) — 4 niveles: Muy probable, Probable, Posible, Poco probable
   - [Matriz de Impacto](../materiales/matriz-impacto.md) — 4 niveles: Crítico, Alto, Medio, Bajo

2. Para cada uno de los siguientes escenarios de riesgo, consulte las matrices y asigne el nivel de probabilidad e impacto que considere apropiado. Utilice la evidencia de los servicios de seguridad y las consideraciones de cada nivel como guía:

### Escenario R-23: Credencial RDS en texto plano en EC2

- **Descripción**: La contraseña maestra de RDS está almacenada en texto plano en un archivo de configuración accesible en las instancias EC2. Cualquier usuario o proceso con acceso a la instancia puede leerla.
- **Evidencia de la Parte 2**: AWS Config identificó Security Groups con puertos 22/3389 abiertos a 0.0.0.0/0, lo que amplía la superficie de ataque para acceder a las instancias EC2 donde reside la credencial.
- **Dimensión afectada**: Confidencialidad
- **Pregunta de probabilidad**: ¿Qué tan probable es que un atacante acceda a la instancia EC2 y lea el archivo de configuración, considerando que los puertos 22/3389 están abiertos a todo internet?
- **Pregunta de impacto**: ¿Qué consecuencias tendría la exposición de la credencial maestra de RDS, considerando que otorga acceso administrativo completo a la base de datos con PII sensible de recurrentes?

### Escenario R-01: Fallo de AZ que degrada el portal

- **Descripción**: Un fallo en una zona de disponibilidad degrada el servicio del portal web. RDS sin Multi-AZ es un punto único de fallo — si la AZ donde reside RDS falla, el portal pierde acceso a la base de datos.
- **Evidencia de la Parte 2**: AWS Config identificó la instancia RDS como no conforme con la regla `rds-multi-az-support`.
- **Dimensión afectada**: Disponibilidad
- **Pregunta de probabilidad**: ¿Qué tan probable es que ocurra un fallo de AZ que afecte a RDS, considerando que RDS no tiene failover automático?
- **Pregunta de impacto**: ¿Qué consecuencias tendría la interrupción prolongada del portal web ciudadano para la ciudadanía y la institución?

### Escenario R-11: Alteración de resoluciones firmadas en S3

- **Descripción**: Un atacante con acceso al bucket S3 de resoluciones podría alterar o eliminar resoluciones firmadas digitalmente, comprometiendo su validez jurídica.
- **Evidencia de la Parte 2**: El bucket de resoluciones tiene Object Lock habilitado pero sin regla de retención por defecto configurada. Sin versionado ni protección adicional documentada.
- **Dimensión afectada**: Integridad
- **Pregunta de probabilidad**: ¿Qué tan probable es que un atacante obtenga acceso al bucket de resoluciones y altere documentos firmados?
- **Pregunta de impacto**: ¿Qué consecuencias tendría la alteración de una resolución con fuerza vinculante firmada digitalmente por el Tribunal de Control Constitucional?

### Escenario R-21: Incidentes no detectados por falta de alarmas

- **Descripción**: CloudWatch está configurado con métricas básicas pero sin alarmas. Los incidentes de seguridad en curso pasan desapercibidos, amplificando el daño potencial.
- **Evidencia de la Parte 2**: Security Hub muestra controles fallidos relacionados con la ausencia de alarmas de CloudWatch. La arquitectura no tiene mecanismos de detección automática.
- **Dimensión afectada**: Detección
- **Pregunta de probabilidad**: ¿Qué tan probable es que un incidente de seguridad pase desapercibido, considerando que no hay alarmas configuradas?
- **Pregunta de impacto**: ¿Qué consecuencias tendría que un ataque en curso (por ejemplo, exfiltración de datos) no sea detectado durante horas o días?

## Paso 3: Completar la Tabla de Análisis de Riesgos

Complete la siguiente tabla con los niveles de probabilidad e impacto que asignó en el Paso 2. Luego, consulte el documento de etapa [etapa-2-2-analisis.md](./etapa-2-2-analisis.md) para comparar sus respuestas con el análisis completo.

| ID | Escenario | Su Probabilidad | Su Impacto | Su Nivel de Riesgo |
|---|---|---|---|---|
| R-23 | Credencial RDS en texto plano en EC2 | _____________ | _____________ | _____________ |
| R-01 | Fallo de AZ que degrada el portal | _____________ | _____________ | _____________ |
| R-11 | Alteración de resoluciones firmadas en S3 | _____________ | _____________ | _____________ |
| R-21 | Incidentes no detectados por falta de alarmas | _____________ | _____________ | _____________ |

**Guía para determinar el nivel de riesgo resultante**:

Combine la probabilidad y el impacto según la siguiente lógica simplificada:

| | Crítico | Alto | Medio | Bajo |
|---|---|---|---|---|
| **Muy probable** | Crítico | Crítico | Alto | Medio |
| **Probable** | Crítico | Alto | Medio | Bajo |
| **Posible** | Alto | Medio | Medio | Bajo |
| **Poco probable** | Medio | Medio | Bajo | Bajo |

> **Nota**: Esta es una versión simplificada de la Matriz de Evaluación de Riesgos completa que utilizará en la Parte 4. La matriz completa con los umbrales de aceptación está disponible en [../materiales/matriz-evaluacion-riesgos.md](../materiales/matriz-evaluacion-riesgos.md).

---

Ahora abra el documento de etapa [etapa-2-2-analisis.md](./etapa-2-2-analisis.md) y compare sus respuestas con el análisis completo de los 24 escenarios de riesgo. Observe:

- La tabla completa de **Asignación de Probabilidad e Impacto** con las justificaciones para cada escenario
- El **Cálculo del Nivel de Riesgo** resultante para los 24 escenarios
- La **Distribución de niveles de riesgo**: 7 Críticos, 8 Altos, 7 Medios, 1 Bajo — el 65% de los riesgos son de nivel Crítico o Alto

**✓ Verificación**: Confirme que:
- Asignó niveles de probabilidad e impacto a los 4 escenarios clave (R-23, R-01, R-11, R-21)
- Determinó el nivel de riesgo resultante para cada escenario
- Comparó sus respuestas con el análisis completo del documento de etapa
- Comprende que los escenarios R-03, R-05, R-23 y R-24 forman una cadena de riesgo crítica

---

Con los niveles de riesgo determinados, está listo para evaluar los riesgos contra los criterios de aceptación en la [Parte 4](../parte-4-evaluacion-de-riesgos/README.md).

## Solución de Problemas

Si encuentra dificultades durante esta parte del laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM
- Errores de límites de cuota de AWS

## Limpieza

Al finalizar el laboratorio completo (Parte 7), deberá eliminar los recursos creados. Consulte las instrucciones en la [Guía de Limpieza](../limpieza/README.md).
