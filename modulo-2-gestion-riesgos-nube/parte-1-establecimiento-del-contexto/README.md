# 📋 Parte 1: Establecimiento del Contexto

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Revisar el Contexto de la Solución](#paso-1-revisar-el-contexto-de-la-solución)
- [Paso 2: Desplegar la Infraestructura del Tribunal](#paso-2-desplegar-la-infraestructura-del-tribunal)
- [Paso 3: Verificar el Despliegue](#paso-3-verificar-el-despliegue)
- [Solución de Problemas](#solución-de-problemas)

## Tiempo Estimado

~10 minutos (sin contar el tiempo de creación de la pila de CloudFormation)

## Objetivos de Aprendizaje

Al completar esta parte, usted será capaz de:

- Comprender la misión institucional del Tribunal de Control Constitucional y sus objetivos de seguridad de la información (OS-01 a OS-05)
- Identificar los componentes de la arquitectura tecnológica actual y sus vulnerabilidades conocidas
- Comprender los criterios de riesgo (probabilidad, impacto, aceptación) y el apetito de riesgo institucional que guiarán todo el proceso de gestión de riesgos
- Desplegar la infraestructura de aplicación del tribunal mediante CloudFormation

## Prerrequisitos

Antes de comenzar, asegúrese de contar con lo siguiente:

- Acceso a la consola de AWS con las credenciales proporcionadas por el instructor
- Región de AWS correcta configurada (será indicada por el instructor)
- Su identificador de participante (`{nombre-participante}`) que utilizará como sufijo en todos los recursos que cree durante el laboratorio
- Los valores de los parámetros de red preexistente proporcionados por el instructor (ID de VPC, IDs de subredes, nombre del bucket de staging)

## Paso 0: Verificación de Región

Antes de crear cualquier recurso, es fundamental confirmar que está trabajando en la región de AWS correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. Crear recursos en la región incorrecta puede generar confusión y dificultar la limpieza posterior. No intente solucionar este error por su cuenta.

## Paso 1: Revisar el Contexto de la Solución

En este paso, revisará el documento de la Etapa 1 del proceso de gestión de riesgos para comprender el contexto completo de la solución que evaluará durante el laboratorio. Este documento establece el marco de referencia que utilizará en todas las partes siguientes.

1. Abra el documento [etapa-1-contexto.md](./etapa-1-contexto.md) y revise las siguientes secciones:

### 1.1 Misión Institucional y Objetivos de Seguridad

Revise la sección **1.0 Misión Institucional y Objetivos de Seguridad** del documento de etapa. Preste especial atención a:

- La **misión institucional** del Tribunal de Control Constitucional: garantizar la supremacía de la Constitución y la vigencia de los derechos fundamentales
- Los **5 objetivos de seguridad de la información** (OS-01 a OS-05):
  - **OS-01**: Integridad de resoluciones y sentencias firmadas digitalmente
  - **OS-02**: Confidencialidad de datos personales sensibles de recurrentes
  - **OS-03**: Disponibilidad del portal web ciudadano
  - **OS-04**: Protección de la infraestructura criptográfica (KMS + Lambda)
  - **OS-05**: Trazabilidad y auditoría de todas las acciones

### 1.2 Arquitectura Tecnológica

Revise la sección **1.2 Contexto Interno** del documento de etapa. Identifique los componentes principales de la arquitectura:

| Componente | Configuración | Ubicación |
|---|---|---|
| VPC | 1 VPC con subredes públicas y privadas | AWS |
| ALB | Application Load Balancer en subredes públicas | Subredes públicas |
| EC2 | 2 instancias con portal web ciudadano | Subredes privadas |
| RDS | MySQL sin Multi-AZ, sin cifrado en reposo | Subred privada |
| S3 | Buckets para documentos jurisdiccionales | Servicio global |
| Lambda | Función de firma digital | Servicio global |
| KMS | Claves de cifrado y firma | Servicio global |
| Security Groups | Puertos 22/3389 abiertos a 0.0.0.0/0 | VPC |

Observe las vulnerabilidades conocidas: credencial de RDS en texto plano en EC2, RDS sin Multi-AZ ni cifrado, Security Groups con puertos excesivos, buckets S3 sin Block Public Access, CloudWatch sin alarmas.

### 1.3 Criterios de Riesgo y Apetito de Riesgo

Revise la sección **1.3 Criterios de Riesgo** del documento de etapa. Estos criterios guiarán las Partes 3 y 4 del laboratorio:

- **Criterios de impacto**: 4 niveles (Crítico, Alto, Medio, Bajo)
- **Criterios de probabilidad**: 4 niveles (Muy probable, Probable, Posible, Poco probable)
- **Criterios de aceptación**: Inaceptable, Requiere tratamiento, Aceptable con monitoreo, Aceptable
- **Apetito de riesgo**: Conservador — tolerancia nula para integridad de resoluciones y confidencialidad de datos sensibles

### 1.4 Método de Evaluación

Revise la sección sobre el **método de evaluación de riesgos**. El laboratorio utiliza el **enfoque basado en activos** (asset-based approach) de ISO/IEC 27005:2022:

1. Identificar amenazas aplicables a cada activo
2. Identificar vulnerabilidades explotables
3. Evaluar probabilidad de explotación
4. Evaluar impacto potencial
5. Determinar nivel de riesgo
6. Comparar contra criterios de aceptación

## Paso 2: Desplegar la Infraestructura del Tribunal

En este paso, desplegará la infraestructura de aplicación del Portal de Gestión Documental y Jurisdiccional mediante la plantilla de CloudFormation `infra-tribunal.yaml`. Esta plantilla crea los recursos de cómputo, base de datos, almacenamiento y seguridad dentro de la infraestructura de red preexistente proporcionada por el instructor. La plantilla incluye un script UserData embebido que instala y configura automáticamente la aplicación web del portal ciudadano en las instancias EC2.

1. Utilice la barra de búsqueda global (parte superior) y escriba `CloudFormation`. Haga clic en el servicio **CloudFormation** en los resultados

2. En el panel de navegación de la izquierda, haga clic en **Pilas** (Stacks)

3. Haga clic en el botón **Crear pila** y seleccione la opción **Con recursos nuevos (estándar)**

4. Descargue el archivo de plantilla [`infra-tribunal.yaml`](../infraestructura/infra-tribunal.yaml) a su computadora local. Este archivo contiene la definición de toda la infraestructura del tribunal que se desplegará

5. En la sección **Especificar plantilla**, seleccione **Cargar un archivo de plantilla**

6. Haga clic en el botón **Elegir archivo** y seleccione el archivo `infra-tribunal.yaml` que descargó en el paso anterior

7. Haga clic en el botón **Siguiente**

8. En la página **Especificar los detalles de la pila**, configure los siguientes parámetros:
   - **Nombre de la pila**: `cfn-tribunal-{nombre-participante}`
   - **NombreParticipante**: Ingrese su identificador de participante (por ejemplo: `luis`, `maria`). Este valor se utilizará como sufijo en todos los recursos desplegados

9. En la sección de parámetros de red, ingrese los valores proporcionados por el instructor:

   | Parámetro | Descripción | Ejemplo |
   |---|---|---|
   | **VpcId** | ID de la VPC compartida | `vpc-0abc123def456` |
   | **PublicSubnet1Id** | Subred pública en AZ-a | `subnet-0abc123...` |
   | **PublicSubnet2Id** | Subred pública en AZ-b | `subnet-0def456...` |
   | **PrivateSubnetEC2AId** | Subred privada EC2 en AZ-a | `subnet-0ghi789...` |
   | **PrivateSubnetEC2BId** | Subred privada EC2 en AZ-b | `subnet-0jkl012...` |
   | **PrivateSubnetRDSId** | Subred privada para RDS | `subnet-0mno345...` |
   | **StagingBucketName** | Bucket S3 de staging con datos de ejemplo | `cfn-instructor-staging-...` |

   > Estos valores corresponden a la infraestructura de red preexistente desplegada por el instructor. Si no los tiene, solicítelos antes de continuar.

10. En el parámetro **ContrasenaRDS**, ingrese la contraseña proporcionada por el instructor para la base de datos RDS

11. Haga clic en el botón **Siguiente**

12. En la página **Configurar opciones de pila**, mantenga las opciones predeterminadas y haga clic en **Siguiente**

13. En la página **Revisar y crear**, desplácese hasta la parte inferior. Marque la casilla **Reconozco que AWS CloudFormation podría crear recursos de IAM con nombres personalizados** y haga clic en el botón **Enviar**

⏱️ **Nota**: La creación de la pila puede tardar entre 10 y 15 minutos. La instancia RDS es el recurso que más tiempo requiere para su aprovisionamiento. Las instancias EC2 dependen de RDS y se crearán después.

**Mientras espera**, puede:
- Revisar la pestaña **Eventos** de la pila para observar el progreso de la creación de cada recurso
- Revisar la pestaña **Plantilla** para examinar la infraestructura que se está desplegando
- Releer las secciones del documento de etapa que considere más relevantes

⚠️ Si la pila muestra el estado `ROLLBACK_COMPLETE` o `CREATE_FAILED`, verifique los eventos de error en la pestaña **Eventos**. Las causas más comunes son: nombre de pila duplicado, parámetros de red incorrectos o permisos insuficientes. Si el problema persiste, notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

## Paso 3: Verificar el Despliegue

Una vez que la pila alcance el estado `CREATE_COMPLETE`, verifique que la infraestructura se desplegó correctamente.

**✓ Verificación**: Confirme que la pila de CloudFormation se creó exitosamente:

1. En la consola de CloudFormation, en el panel de navegación de la izquierda, haga clic en **Pilas**. Localice la pila `cfn-tribunal-{nombre-participante}` y confirme que su estado es **CREATE_COMPLETE**

2. Haga clic en el nombre de la pila para abrir su detalle. En la pestaña **Salidas** (Outputs), localice los siguientes valores que utilizará en las partes siguientes del laboratorio:
   - **ALBDNSName**: URL del portal web del tribunal
   - **BucketResolucionesName**: Nombre del bucket S3 de resoluciones
   - **BucketDocumentosName**: Nombre del bucket S3 de documentos
   - **RDSInstanceId**: Identificador de la instancia RDS
   - **LambdaFirmaArn**: ARN de la función Lambda de firma digital
   - **KMSKeyArn**: ARN de la clave KMS

3. Copie el valor de **ALBDNSName** y péguelo en una nueva pestaña de su navegador (por ejemplo: `http://alb-tribunal-{nombre-participante}-123456789.us-east-1.elb.amazonaws.com`)

4. Verifique que el portal web del Tribunal de Control Constitucional carga correctamente y muestra:
   - El nombre de la institución
   - Un formulario de búsqueda de resoluciones
   - La capacidad de buscar resoluciones por palabra clave: escriba `Amparo` en el campo de búsqueda y haga clic en **Buscar**. Confirme que aparecen resultados en la tabla

**✓ Verificación**: Confirme que:
- La pila `cfn-tribunal-{nombre-participante}` está en estado **CREATE_COMPLETE**
- El portal web es accesible a través de la URL del ALB y muestra el formulario de búsqueda de resoluciones del Tribunal de Control Constitucional

⚠️ Si el portal web no carga o muestra un error de conexión, es posible que las instancias EC2 aún estén inicializándose. Espere 2-3 minutos y vuelva a intentar. Si el problema persiste, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) o notifique al instructor de inmediato. No intente solucionar este error por su cuenta.

---

Con el contexto establecido y la infraestructura desplegada, está listo para comenzar la identificación de riesgos en la [Parte 2](../parte-2-identificacion-de-riesgos/README.md).

## Solución de Problemas

Si encuentra dificultades durante esta parte del laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM
- Errores de límites de cuota de AWS

## Limpieza

Al finalizar el laboratorio completo (Parte 7), deberá eliminar los recursos creados. Consulte las instrucciones en la [Guía de Limpieza](../limpieza/README.md).
