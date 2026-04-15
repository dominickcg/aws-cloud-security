# 🔍 Parte 2: Identificación de Riesgos

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Revisar Reglas de Conformidad en AWS Config](#paso-1-revisar-reglas-de-conformidad-en-aws-config)
- [Paso 2: Revisar Vulnerabilidades en Amazon Inspector](#paso-2-revisar-vulnerabilidades-en-amazon-inspector)
- [Paso 3: Revisar Datos Sensibles en Amazon Macie](#paso-3-revisar-datos-sensibles-en-amazon-macie)
- [Paso 4: Consolidar Hallazgos](#paso-4-consolidar-hallazgos)
- [Solución de Problemas](#solución-de-problemas)

## Tiempo Estimado

~25 minutos

## Objetivos de Aprendizaje

Al completar esta parte, usted será capaz de:

- Utilizar AWS Config para identificar recursos no conformes con reglas de seguridad pre-configuradas
- Utilizar Amazon Inspector para identificar vulnerabilidades de software (CVEs) en instancias EC2 y funciones Lambda
- Utilizar Amazon Macie para descubrir datos sensibles (PII) almacenados en buckets S3
- Consolidar los hallazgos de múltiples servicios de seguridad en un inventario de vulnerabilidades que complementa los escenarios de riesgo R-01 a R-24

## Prerrequisitos

Antes de comenzar, asegúrese de contar con lo siguiente:

- Parte 1 completada: pila `cfn-tribunal-{nombre-participante}` en estado **CREATE_COMPLETE**
- Portal web del tribunal accesible a través de la URL del ALB
- Documento de etapa [etapa-2-1-identificacion.md](./etapa-2-1-identificacion.md) disponible para consulta

## Paso 0: Verificación de Región

Antes de navegar a los servicios de seguridad, confirme que está trabajando en la región correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. Revisar servicios de seguridad en la región incorrecta mostrará hallazgos que no corresponden a su infraestructura. No intente solucionar este error por su cuenta.

---

> **Enfoque basado en activos para la identificación de riesgos**
>
> En la Parte 1, revisó que el método de evaluación utiliza el **enfoque basado en activos** de ISO/IEC 27005:2022. En esta parte, utilizará tres servicios de AWS como herramientas de identificación:
>
> - **AWS Config**: Evalúa la configuración de los recursos contra reglas de conformidad, identificando vulnerabilidades de configuración (Security Groups con puertos abiertos, RDS sin cifrado, S3 sin Block Public Access).
> - **Amazon Inspector**: Escanea instancias EC2 y funciones Lambda para identificar vulnerabilidades de software (CVEs) con puntuación de severidad.
> - **Amazon Macie**: Descubre y clasifica datos sensibles en buckets S3, identificando qué buckets contienen PII.
>
> Los hallazgos de estos servicios proporcionan evidencia real que complementa los 24 escenarios de riesgo documentados en el documento de etapa [etapa-2-1-identificacion.md](./etapa-2-1-identificacion.md).

## Paso 1: Revisar Reglas de Conformidad en AWS Config

AWS Config evalúa continuamente la configuración de los recursos de AWS contra reglas de conformidad. El instructor pre-configuró 4 reglas que detectan vulnerabilidades relevantes para la arquitectura del tribunal.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Config`. Haga clic en el servicio **Config** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Reglas** (Rules)

3. Revise las 4 reglas de conformidad pre-configuradas y su estado de cumplimiento:

   | Regla | Qué evalúa | Recurso no conforme esperado |
   |---|---|---|
   | `rds-storage-encrypted` | Cifrado en reposo de instancias RDS | La instancia RDS del tribunal (sin cifrado) |
   | `rds-multi-az-support` | Configuración Multi-AZ de instancias RDS | La instancia RDS del tribunal (sin Multi-AZ) |
   | `s3-bucket-public-read-prohibited` | Block Public Access en buckets S3 | El bucket de documentos/PII (sin Block Public Access) |
   | `restricted-common-ports` | Puertos restringidos en Security Groups | Security Groups de EC2 (puertos 22/3389 abiertos a 0.0.0.0/0) |

4. Haga clic en el nombre de la regla `rds-storage-encrypted` para ver su detalle

5. En la sección **Recursos en el alcance** (Resources in scope), identifique la instancia RDS de su pila que aparece como **No conforme** (Noncompliant). Esta es la instancia RDS del tribunal que fue desplegada sin cifrado en reposo — una vulnerabilidad intencional que corresponde a los escenarios de riesgo R-05 y R-06

6. Regrese a la lista de reglas y repita el proceso para las reglas restantes:
   - Haga clic en `rds-multi-az-support` e identifique la instancia RDS como no conforme (corresponde a R-01 y R-07)
   - Haga clic en `s3-bucket-public-read-prohibited` e identifique el bucket de documentos/PII como no conforme (corresponde a R-09)
   - Haga clic en `restricted-common-ports` e identifique los Security Groups de EC2 como no conformes (corresponde a R-03 y R-18)

⏱️ **Nota**: AWS Config puede tardar entre 5 y 10 minutos en evaluar los recursos después del despliegue de la pila. Si alguna regla muestra "Sin recursos evaluados", espere unos minutos y actualice la página.

**✓ Verificación**: Confirme que identificó al menos los siguientes recursos no conformes:
- Instancia RDS sin cifrado en reposo (`rds-storage-encrypted`: No conforme)
- Instancia RDS sin Multi-AZ (`rds-multi-az-support`: No conforme)
- Bucket S3 sin Block Public Access (`s3-bucket-public-read-prohibited`: No conforme)
- Security Groups con puertos excesivos (`restricted-common-ports`: No conforme)

⚠️ Si no ve ninguna regla de conformidad o recibe un error de permisos, notifique al instructor de inmediato. AWS Config es un servicio compartido configurado por el instructor. No intente solucionar este error por su cuenta.

## Paso 2: Revisar Vulnerabilidades en Amazon Inspector

Amazon Inspector escanea continuamente las instancias EC2 y funciones Lambda para identificar vulnerabilidades de software (CVEs) y exposición de red. Los hallazgos incluyen una puntuación de severidad ajustada al entorno.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Inspector`. Haga clic en el servicio **Inspector** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Hallazgos** (Findings) y seleccione **Por instancia** (By instance) o **Todos los hallazgos** (All findings)

3. Revise los hallazgos de vulnerabilidades. Para cada hallazgo, observe:
   - **Recurso afectado**: Identifique si corresponde a una instancia EC2 o función Lambda de su pila (busque recursos con su sufijo `{nombre-participante}`)
   - **Severidad**: CRITICAL, HIGH, MEDIUM o LOW
   - **CVE asociado**: Identificador de la vulnerabilidad (por ejemplo: CVE-2024-XXXX)
   - **Descripción**: Detalle de la vulnerabilidad y su vector de ataque

4. Filtre los hallazgos por severidad haciendo clic en el filtro **Severidad** y seleccionando **CRITICAL** y **HIGH** para enfocarse en las vulnerabilidades más relevantes

5. Identifique hallazgos relevantes para la arquitectura del tribunal:
   - **Vulnerabilidades en EC2**: Pueden corresponder a paquetes del sistema operativo sin parchear o servicios expuestos. Estas vulnerabilidades alimentan los escenarios R-03 (acceso no autorizado a EC2) y R-04 (defacement del portal)
   - **Vulnerabilidades en Lambda**: Pueden corresponder a dependencias con vulnerabilidades conocidas. Estas alimentan los escenarios R-13 (compromiso de la función de firma) y R-14 (abuso del rol IAM)

6. Seleccione un hallazgo de severidad CRITICAL o HIGH y revise su detalle completo: descripción de la vulnerabilidad, puntuación CVSS, vector de ataque y recomendación de remediación

⏱️ **Nota**: Amazon Inspector puede tardar entre 5 y 15 minutos en completar el escaneo inicial de las instancias EC2 después del despliegue. Si no ve hallazgos, espere unos minutos y actualice la página.

**✓ Verificación**: Confirme que:
- Amazon Inspector muestra hallazgos de vulnerabilidades para las instancias EC2 de su pila
- Identificó al menos un hallazgo de severidad CRITICAL o HIGH con su CVE asociado
- Comprende cómo las vulnerabilidades de software en EC2 y Lambda alimentan los escenarios de riesgo R-03, R-04, R-13 y R-14

⚠️ Si Amazon Inspector no muestra ningún hallazgo después de 15 minutos, notifique al instructor de inmediato. Amazon Inspector es un servicio compartido habilitado por el instructor. No intente solucionar este error por su cuenta.

## Paso 3: Revisar Datos Sensibles en Amazon Macie

Amazon Macie utiliza machine learning y pattern matching para descubrir y clasificar datos sensibles almacenados en buckets S3. El instructor habilitó el descubrimiento automático de datos sensibles, que analiza los buckets S3 de la cuenta.

1. Utilice la barra de búsqueda global (parte superior) y escriba `Macie`. Haga clic en el servicio **Macie** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Buckets de S3** (S3 buckets)

3. En la lista de buckets, identifique los buckets de su pila (busque buckets con su sufijo `{nombre-participante}`). Observe la columna **Sensibilidad** (Sensitivity) que indica si Macie detectó datos sensibles en cada bucket

4. Haga clic en el nombre del bucket de documentos/PII de su pila para ver su detalle

5. Revise la información de sensibilidad del bucket:
   - **Objetos clasificados**: Cantidad de objetos que Macie analizó
   - **Datos sensibles detectados**: Tipos de PII encontrados (nombres, DNI, emails, teléfonos, direcciones, datos de salud, datos financieros)
   - **Postura de seguridad del bucket**: Configuración de acceso público, cifrado, versionado

6. En el panel de navegación de la izquierda, haga clic en **Hallazgos** (Findings) para ver los hallazgos detallados de datos sensibles

7. Revise los hallazgos de Macie. Para cada hallazgo, observe:
   - **Tipo de hallazgo**: Categoría de datos sensibles detectados (por ejemplo: `SensitiveData:S3Object/Personal`)
   - **Bucket afectado**: Nombre del bucket donde se encontraron los datos
   - **Severidad**: Nivel de severidad del hallazgo
   - **Categorías de PII**: Tipos específicos de datos personales detectados

8. Identifique los hallazgos relevantes para la arquitectura del tribunal:
   - El archivo `recurrentes.csv` contiene PII ficticia que simula datos de recurrentes del tribunal: nombres, DNI, emails, teléfonos, direcciones, y datos sensibles de salud, detención y financieros
   - Estos hallazgos alimentan los escenarios R-06 (exfiltración masiva de PII), R-09 (exposición pública de documentos) y R-10 (exfiltración de proyectos de resolución)

⏱️ **Nota**: El descubrimiento automático de datos sensibles de Macie puede tardar entre 10 y 30 minutos en generar hallazgos para buckets nuevos. Si no ve hallazgos de sensibilidad, espere y actualice la página. El instructor puede confirmar si los hallazgos ya están disponibles.

**✓ Verificación**: Confirme que:
- Amazon Macie muestra los buckets S3 de su pila en la lista de buckets
- Al menos un bucket muestra datos sensibles detectados (PII)
- Identificó las categorías de datos personales presentes en los buckets (nombres, DNI, datos de salud, etc.)

⚠️ Si Amazon Macie no muestra ningún bucket o no tiene hallazgos de sensibilidad después de 30 minutos, notifique al instructor de inmediato. Amazon Macie es un servicio compartido habilitado por el instructor. No intente solucionar este error por su cuenta.

## Paso 4: Consolidar Hallazgos

En este paso, consolidará los hallazgos de los tres servicios de seguridad en una lista de vulnerabilidades identificadas que complementa los 24 escenarios de riesgo documentados en [etapa-2-1-identificacion.md](./etapa-2-1-identificacion.md).

1. Revise el documento de etapa [etapa-2-1-identificacion.md](./etapa-2-1-identificacion.md), específicamente la tabla **Resumen de Escenarios de Riesgo (R-01 a R-24)**

2. Compare los hallazgos que identificó en los Pasos 1-3 con los escenarios documentados:

   | Servicio | Hallazgo | Escenarios de riesgo relacionados |
   |---|---|---|
   | **AWS Config** | RDS sin cifrado en reposo | R-05, R-06 |
   | **AWS Config** | RDS sin Multi-AZ | R-01, R-07 |
   | **AWS Config** | S3 sin Block Public Access | R-09, R-10 |
   | **AWS Config** | Security Groups con puertos 22/3389 abiertos | R-03, R-18 |
   | **Amazon Inspector** | CVEs en instancias EC2 | R-03, R-04 |
   | **Amazon Inspector** | Vulnerabilidades en función Lambda | R-13, R-14 |
   | **Amazon Macie** | PII detectada en buckets S3 | R-06, R-09, R-10 |

3. Observe cómo los hallazgos de los servicios de AWS proporcionan **evidencia real** de las vulnerabilidades que fueron identificadas teóricamente en el documento de etapa. Esta evidencia será el insumo para el análisis de probabilidad e impacto en la Parte 3

4. Identifique la **cadena de riesgo** más crítica documentada en el documento de etapa:

   ```
   R-03 (Compromiso de EC2) → R-23 (Exposición de credencial) → R-05 (Acceso a RDS) → R-06 (Exfiltración de PII)
   ```

   Los hallazgos de Config (puertos abiertos), Inspector (CVEs en EC2) y Macie (PII en S3) confirman que esta cadena es viable en la arquitectura actual

**✓ Verificación**: Confirme que:
- Revisó los hallazgos de los tres servicios de seguridad (AWS Config, Amazon Inspector, Amazon Macie)
- Identificó al menos 4 vulnerabilidades de configuración en AWS Config
- Identificó al menos 1 vulnerabilidad de software (CVE) en Amazon Inspector
- Identificó datos sensibles (PII) en al menos 1 bucket S3 en Amazon Macie
- Comprende cómo los hallazgos se relacionan con los escenarios de riesgo R-01 a R-24

---

Con las vulnerabilidades identificadas y la evidencia de los servicios de seguridad, está listo para analizar la probabilidad e impacto de los riesgos en la [Parte 3](../parte-3-analisis-de-riesgos/README.md).

## Solución de Problemas

Si encuentra dificultades durante esta parte del laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM
- Errores de límites de cuota de AWS

## Limpieza

Al finalizar el laboratorio completo (Parte 7), deberá eliminar los recursos creados. Consulte las instrucciones en la [Guía de Limpieza](../limpieza/README.md).
