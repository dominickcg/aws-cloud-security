# Matriz de Evaluación de Riesgos

Material de referencia para la **Etapa 2.3 — Evaluación de Riesgos** del proceso de gestión de riesgos según ISO/IEC 27005:2022.

Utilice esta matriz para determinar el nivel de riesgo resultante cruzando la probabilidad y el impacto asignados en la Etapa 2.2, y para comparar el resultado contra los umbrales de aceptación del tribunal.

---

## Matriz 4x4: Probabilidad × Impacto

| | **Bajo (1)** | **Medio (2)** | **Alto (3)** | **Crítico (4)** |
|---|:---:|:---:|:---:|:---:|
| **Muy probable (4)** | 4 — Aceptable con monitoreo | 8 — Requiere tratamiento | 12 — Inaceptable | 16 — Inaceptable |
| **Probable (3)** | 3 — Aceptable con monitoreo | 6 — Requiere tratamiento | 9 — Requiere tratamiento | 12 — Inaceptable |
| **Posible (2)** | 2 — Aceptable | 4 — Aceptable con monitoreo | 6 — Requiere tratamiento | 8 — Requiere tratamiento |
| **Poco probable (1)** | 1 — Aceptable | 2 — Aceptable | 3 — Aceptable con monitoreo | 4 — Aceptable con monitoreo |

---

## Umbrales de Aceptación

| Rango de Valor | Clasificación | Descripción | Acción requerida |
|:---:|---|---|---|
| **12 – 16** | Inaceptable | Riesgo que compromete la integridad de resoluciones firmadas, la confidencialidad de datos sensibles de recurrentes, o cualquier riesgo de nivel Crítico | Tratamiento inmediato. Escalar al Jefe de la Oficina de TI y, si involucra decisiones presupuestarias significativas, al Pleno del Tribunal |
| **6 – 9** | Requiere tratamiento | Riesgos de nivel Alto, riesgos que afecten la disponibilidad del portal por más de 4 horas, o riesgos que expongan datos personales de cualquier categoría | Implementar controles de tratamiento. Definir responsable y plazo de implementación |
| **3 – 4** | Aceptable con monitoreo | Riesgos de nivel Medio con controles de detección existentes (alarmas, logs), o riesgos donde el costo de tratamiento supera significativamente el impacto potencial | Aceptar con monitoreo continuo. Implementar controles de detección si no existen |
| **1 – 2** | Aceptable | Riesgos de nivel Bajo con controles existentes efectivos | Aceptar. Documentar la decisión y revisar en la próxima evaluación semestral |

---

## Guía de Uso

1. Para cada escenario de riesgo, ubique la **probabilidad** (fila) y el **impacto** (columna) asignados en la Etapa 2.2.
2. El valor en la intersección es el **nivel de riesgo resultante** (Probabilidad × Impacto).
3. Compare el nivel de riesgo contra los **umbrales de aceptación** para determinar la clasificación.
4. Priorice los riesgos clasificados como **Inaceptable** para tratamiento inmediato en la Etapa 3.

> **Nota**: Independientemente del valor numérico, cualquier riesgo que comprometa la integridad de resoluciones firmadas o la confidencialidad de datos sensibles de recurrentes se clasifica automáticamente como **Inaceptable** según el apetito de riesgo institucional del tribunal.

---

*Fuente: Etapa 1 — Establecimiento del Contexto, sección 1.3 (Criterios de Riesgo)*
