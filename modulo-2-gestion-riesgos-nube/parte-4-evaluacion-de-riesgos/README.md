# ⚖️ Parte 4: Evaluación de Riesgos

## Índice

- [Tiempo Estimado](#tiempo-estimado)
- [Objetivos de Aprendizaje](#objetivos-de-aprendizaje)
- [Prerrequisitos](#prerrequisitos)
- [Paso 0: Verificación de Región](#paso-0-verificación-de-región)
- [Paso 1: Comprender los Criterios de Aceptación del Tribunal](#paso-1-comprender-los-criterios-de-aceptación-del-tribunal)
- [Paso 2: Clasificar los Riesgos según Umbrales de Aceptación](#paso-2-clasificar-los-riesgos-según-umbrales-de-aceptación)
- [Paso 3: Identificar Cadenas de Riesgo y Priorizar](#paso-3-identificar-cadenas-de-riesgo-y-priorizar)
- [Paso 4: Completar la Tabla de Evaluación de Riesgos](#paso-4-completar-la-tabla-de-evaluación-de-riesgos)
- [Solución de Problemas](#solución-de-problemas)

## Tiempo Estimado

~10 minutos

## Objetivos de Aprendizaje

Al completar esta parte, usted será capaz de:

- Comparar los niveles de riesgo calculados en la Parte 3 contra los umbrales de aceptación del tribunal utilizando la Matriz de Evaluación de Riesgos
- Clasificar cada riesgo como Inaceptable, Requiere tratamiento, Aceptable con monitoreo o Aceptable
- Identificar cadenas de riesgo donde un escenario habilita otros, y priorizar los riesgos que requieren tratamiento inmediato

## Prerrequisitos

Antes de comenzar, asegúrese de contar con lo siguiente:

- Parte 3 completada: niveles de probabilidad, impacto y riesgo asignados a los escenarios clave
- Documento de etapa [etapa-2-3-evaluacion.md](./etapa-2-3-evaluacion.md) disponible para consulta
- Material de referencia disponible:
  - [Matriz de Evaluación de Riesgos](../materiales/matriz-evaluacion-riesgos.md)

## Paso 0: Verificación de Región

Antes de continuar, confirme que está trabajando en la región correcta.

1. Verifique que está trabajando en la región correcta:
   - En la esquina superior derecha de la consola de AWS, observe el nombre de la región que aparece junto a su nombre de usuario
   - Confirme que dice la región estipulada por el instructor
   - Si no es correcta, haga clic en el nombre de la región y seleccione la región indicada por el instructor en el menú desplegable

⚠️ Si no está seguro de cuál es la región correcta, consulte al instructor antes de continuar. No intente solucionar este error por su cuenta.

---

> **Del análisis a la evaluación: decidir qué riesgos son aceptables**
>
> En la Parte 3, asignó niveles de probabilidad e impacto a los escenarios de riesgo y determinó su nivel de riesgo resultante. Ahora, en la Etapa 2.3 del proceso de ISO/IEC 27005:2022, comparará esos niveles contra los **criterios de aceptación** definidos por el tribunal en la Etapa 1 para decidir cuáles son aceptables y cuáles requieren tratamiento.
>
> Esta parte no requiere navegación en la consola de AWS — trabajará exclusivamente con las matrices de referencia y el documento de etapa.

## Paso 1: Comprender los Criterios de Aceptación del Tribunal

Los criterios de aceptación definen los umbrales que determinan si un riesgo es tolerable o si requiere acción. Estos criterios fueron establecidos en la Etapa 1 (Establecimiento del Contexto) y reflejan el apetito de riesgo institucional del tribunal.

1. Abra la [Matriz de Evaluación de Riesgos](../materiales/matriz-evaluacion-riesgos.md) y revise la sección **Umbrales de Aceptación**

2. Identifique las 4 clasificaciones posibles para cada riesgo:

   | Clasificación | Criterio | Acción requerida |
   |---|---|---|
   | **Inaceptable** | Riesgos de nivel Crítico. Cualquier riesgo que comprometa la integridad de resoluciones firmadas o la confidencialidad de datos sensibles de recurrentes | Tratamiento inmediato |
   | **Requiere tratamiento** | Riesgos de nivel Alto. Riesgos que afecten la disponibilidad del portal por más de 4 horas. Riesgos que expongan datos personales | Implementar controles de tratamiento |
   | **Aceptable con monitoreo** | Riesgos de nivel Medio, siempre que existan controles de detección | Aceptar con monitoreo continuo |
   | **Aceptable** | Riesgos de nivel Bajo con controles existentes efectivos | Aceptar y documentar la decisión |

3. Observe la regla especial del apetito de riesgo del tribunal:

   > Independientemente del valor numérico, cualquier riesgo que comprometa la **integridad de resoluciones firmadas** o la **confidencialidad de datos sensibles de recurrentes** se clasifica automáticamente como **Inaceptable**.

## Paso 2: Clasificar los Riesgos según Umbrales de Aceptación

Utilizando la Matriz de Evaluación de Riesgos y los niveles de riesgo del documento de etapa [etapa-2-2-analisis.md](../parte-3-analisis-de-riesgos/etapa-2-2-analisis.md), clasifique los escenarios de riesgo.

1. Abra la [Matriz de Evaluación de Riesgos](../materiales/matriz-evaluacion-riesgos.md) y ubique la **Matriz 4x4: Probabilidad × Impacto**

2. Para cada escenario de riesgo, ubique la intersección de su probabilidad (fila) y su impacto (columna) en la matriz. El valor resultante determina la clasificación:

   | Rango de Valor | Clasificación |
   |:---:|---|
   | 12 – 16 | Inaceptable |
   | 6 – 9 | Requiere tratamiento |
   | 3 – 4 | Aceptable con monitoreo |
   | 1 – 2 | Aceptable |

3. Comience clasificando los 4 escenarios que analizó en la Parte 3:

   **R-23 — Credencial RDS en texto plano en EC2**
   - Nivel de riesgo de la Parte 3: Probabilidad Muy probable × Impacto Crítico = **16 (Inaceptable)**
   - Justificación: Compromete la confidencialidad de la credencial que da acceso directo a datos sensibles de recurrentes

   **R-01 — Fallo de AZ que degrada el portal**
   - Nivel de riesgo de la Parte 3: Probabilidad Posible × Impacto Alto = **6 (Requiere tratamiento)**
   - Justificación: Afecta la disponibilidad del portal por más de 4 horas al no tener failover automático

   **R-11 — Alteración de resoluciones firmadas en S3**
   - Nivel de riesgo de la Parte 3: Probabilidad Probable × Impacto Crítico = **12 (Inaceptable)**
   - Justificación: Compromete la integridad de resoluciones con valor jurídico vinculante — inaceptable por apetito de riesgo

   **R-21 — Incidentes no detectados por falta de alarmas**
   - Nivel de riesgo de la Parte 3: Probabilidad Muy probable × Impacto Crítico = **16 (Inaceptable)**
   - Justificación: Permite que ataques en curso pasen desapercibidos, amplificando todos los demás riesgos

4. Ahora consulte el documento de etapa [etapa-2-3-evaluacion.md](./etapa-2-3-evaluacion.md) para ver la clasificación completa de los 24 escenarios de riesgo. Observe la distribución:

   | Clasificación | Cantidad | Porcentaje |
   |---|:---:|:---:|
   | Inaceptable | 7 | 29% |
   | Requiere tratamiento | 9 | 38% |
   | Aceptable con monitoreo | 7 | 29% |
   | Aceptable | 1 | 4% |

   El **67% de los riesgos** (16 de 24) son Inaceptables o Requieren tratamiento, lo que confirma que la arquitectura actual del tribunal tiene deficiencias significativas de seguridad que deben abordarse.

## Paso 3: Identificar Cadenas de Riesgo y Priorizar

No todos los riesgos Inaceptables tienen la misma urgencia. Algunos riesgos están encadenados: la materialización de uno habilita o amplifica otros. Identificar estas cadenas es clave para priorizar el tratamiento.

1. Analice la siguiente cadena de riesgo, que representa el vector de ataque más crítico de la arquitectura:

   ```
   R-03 (Compromiso de EC2)
     → R-23 (Credencial en texto plano expuesta)
       → R-05 (Acceso no autorizado a RDS)
         → R-06 (Exfiltración masiva de PII)
   ```

   Esta cadena significa que:
   - Un atacante que comprometa una instancia EC2 (**R-03**) encuentra la contraseña de RDS en texto plano (**R-23**)
   - Con esa credencial, accede directamente a la base de datos con datos personales sensibles (**R-05**)
   - Una vez dentro de RDS, puede exfiltrar masivamente la PII de recurrentes (**R-06**)

   Los 4 escenarios de esta cadena están clasificados como **Inaceptable**. Un solo control que rompa esta cadena (eliminando la credencial en texto plano) trata simultáneamente los 4 riesgos.

2. Revise las prioridades de tratamiento recomendadas en el documento de etapa [etapa-2-3-evaluacion.md](./etapa-2-3-evaluacion.md), sección **Priorización de Riesgos para Tratamiento**:

   | Prioridad | Riesgos | Tratamiento recomendado | Justificación |
   |:---:|---|---|---|
   | 1 | R-03, R-23, R-05, R-06 | AWS Secrets Manager | Rompe la cadena de riesgo más crítica. Un solo control trata 4 riesgos Inaceptables |
   | 2 | R-02, R-04, R-08 | AWS WAF | Protege el punto de entrada público (portal web) contra inyección SQL y ataques web |
   | 3 | R-11, R-12 | S3 Object Lock | Garantiza la inmutabilidad de resoluciones firmadas — cero tolerancia en integridad |
   | 4 | R-07, R-12 | AWS Backup | Asegura la recuperabilidad de datos jurisdiccionales ante pérdida de RDS |

3. Observe cómo la priorización considera:
   - **Cadenas de riesgo**: La Prioridad 1 rompe una cadena de 4 riesgos Inaceptables con un solo control
   - **Superficie de ataque**: La Prioridad 2 protege el punto de entrada público
   - **Apetito de riesgo**: La Prioridad 3 aborda la cero tolerancia del tribunal en integridad de resoluciones
   - **Continuidad**: La Prioridad 4 asegura la recuperabilidad de datos

## Paso 4: Completar la Tabla de Evaluación de Riesgos

Complete la siguiente tabla con la clasificación y prioridad de cada riesgo. Utilice la [Matriz de Evaluación de Riesgos](../materiales/matriz-evaluacion-riesgos.md) y el documento de etapa [etapa-2-3-evaluacion.md](./etapa-2-3-evaluacion.md) como referencia.

| ID | Escenario | Nivel de Riesgo | Su Clasificación | Su Prioridad |
|---|---|---|---|---|
| R-03 | Compromiso de EC2 por vulnerabilidades | Crítico | _____________ | _____________ |
| R-23 | Credencial RDS en texto plano en EC2 | Crítico | _____________ | _____________ |
| R-05 | Acceso no autorizado a RDS | Crítico | _____________ | _____________ |
| R-06 | Exfiltración masiva de PII | Crítico | _____________ | _____________ |
| R-08 | Inyección SQL en el portal web | Crítico | _____________ | _____________ |
| R-21 | Incidentes no detectados | Crítico | _____________ | _____________ |
| R-24 | Sin rotación de credenciales | Crítico | _____________ | _____________ |
| R-01 | Fallo de AZ que degrada el portal | Alto | _____________ | _____________ |
| R-02 | Ataque DDoS al portal web | Alto | _____________ | _____________ |
| R-04 | Defacement del portal web | Alto | _____________ | _____________ |
| R-07 | Pérdida de datos por fallo de RDS | Alto | _____________ | _____________ |
| R-09 | Exposición de datos personales en S3 | Alto | _____________ | _____________ |
| R-10 | Acceso a documentos antes de publicación | Alto | _____________ | _____________ |
| R-11 | Alteración de resoluciones firmadas | Alto | _____________ | _____________ |
| R-13 | Compromiso del sistema de firma digital | Alto | _____________ | _____________ |
| R-19 | Sin registro de tráfico de red | Alto | _____________ | _____________ |
| R-12 | Eliminación de sentencias históricas | Medio | _____________ | _____________ |
| R-14 | Escalamiento de privilegios IAM | Medio | _____________ | _____________ |
| R-16 | Compromiso de clave KMS | Medio | _____________ | _____________ |
| R-17 | Eliminación de clave KMS | Medio | _____________ | _____________ |
| R-18 | Modificación no autorizada de Security Groups | Medio | _____________ | _____________ |
| R-20 | Actividad anómala en VPN | Medio | _____________ | _____________ |
| R-22 | Manipulación de logs de auditoría | Medio | _____________ | _____________ |
| R-15 | Fallo de Lambda de firma digital | Bajo | _____________ | _____________ |

**✓ Verificación**: Confirme que:
- Clasificó los 24 escenarios de riesgo según los umbrales de aceptación (Inaceptable, Requiere tratamiento, Aceptable con monitoreo, Aceptable)
- Identificó la cadena R-03 → R-23 → R-05 → R-06 como la prioridad más alta de tratamiento
- Comprende que 7 riesgos son Inaceptables y 9 Requieren tratamiento, sumando el 67% del total
- Asignó prioridades de tratamiento a los riesgos que lo requieren

---

Con los riesgos evaluados y priorizados, está listo para implementar los controles de tratamiento en la [Parte 5](../parte-5-tratamiento-de-riesgos/README.md).

## Solución de Problemas

Si encuentra dificultades durante esta parte del laboratorio, consulte la [Guía de Solución de Problemas](../TROUBLESHOOTING.md) que contiene soluciones a errores comunes.

**Errores que requieren asistencia del instructor:**
- Errores de permisos IAM
- Errores de límites de cuota de AWS

## Limpieza

Al finalizar el laboratorio completo (Parte 7), deberá eliminar los recursos creados. Consulte las instrucciones en la [Guía de Limpieza](../limpieza/README.md).
