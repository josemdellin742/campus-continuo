# Campus Continuo
## Backlog técnico del proyecto

**Proyecto:** Integrador Unidad III  
**Plataforma:** Microsoft Azure  
**Responsable:** Estudiante encargado del proyecto  
**Estado general:** En desarrollo

## 1. Objetivo

Organizar las actividades técnicas necesarias para implementar, validar y documentar Campus Continuo, estableciendo prioridades, responsables, dependencias y evidencias.

## 2. Backlog priorizado

| ID | Actividad | Prioridad | Responsable rotativo | Evidencia esperada |
|---|---|---|---|---|
| T01 | Definir requisitos y alcance | Alta | Analista | alcance.md |
| T02 | Diseñar arquitectura y documentar ADR | Alta | Arquitecto | arquitectura.md y adr.md |
| T03 | Crear estructura modular Bicep | Crítica | Infraestructura | Archivos Bicep |
| T04 | Crear parámetros DEV y PROD simulado | Alta | Infraestructura | Archivos de parámetros |
| T05 | Configurar etiquetas y convenciones | Alta | Gobierno | Evidencia de etiquetas |
| T06 | Proponer políticas Azure Policy | Alta | Seguridad | Definición y prueba de política |
| T07 | Configurar identidad administrada y RBAC | Crítica | Seguridad | Asignaciones de roles |
| T08 | Implementar API HTTP | Crítica | Desarrollo | Solicitud HTTP exitosa |
| T09 | Configurar cola y procesamiento | Crítica | Integración | Mensajes procesados |
| T10 | Implementar persistencia y documentos | Alta | Datos | Registro y archivo almacenado |
| T11 | Configurar reintentos, idempotencia y DLQ | Alta | Integración | Pruebas de errores |
| T12 | Diseñar pipeline de despliegue | Alta | DevOps | Pipeline documentado |
| T13 | Configurar métricas, logs y alertas | Alta | Operaciones | Panel y tres alertas |
| T14 | Ejecutar pruebas de continuidad | Alta | Operaciones | Informe de prueba |
| T15 | Elaborar estimación de costos | Media | FinOps | Informe de costos |
| T16 | Preparar video y presentación | Alta | Documentación | Video y diapositivas |

## 3. Asignación de responsabilidades rotativas

Debido a que el proyecto se desarrolla individualmente, se utilizarán roles técnicos rotativos. Una misma persona asumirá los distintos roles según la actividad.

| Rol | Responsabilidad |
|---|---|
| Analista | Requisitos y documentación |
| Arquitecto | Diseño y decisiones técnicas |
| Infraestructura | Desarrollo de plantillas Bicep |
| Seguridad | RBAC, identidad y políticas |
| Desarrollo | API y procesamiento |
| Operaciones | Monitoreo y continuidad |
| FinOps | Estimación y optimización de costos |

## 4. Plan de ejecución

| Fase | Actividades | Resultado |
|---|---|---|
| Semana 1 | T01, T02 y documentación | Diseño y arquitectura |
| Semana 2 | T03, T04, T05, T06, T07 y T12 | Infraestructura y gobierno |
| Semana 3 | T08, T09, T10, T11, T13 y T14 | Integración y operación |
| Semana 4 | T15, T16 y validación general | Evidencias y defensa |

**Plan de contingencia:** Debido al plazo reducido, las actividades se ejecutarán de manera intensiva, priorizando primero la infraestructura mínima, el flujo funcional y las evidencias obligatorias.

## 5. Criterios de finalización

Una actividad se considerará terminada cuando:

- Su implementación o diseño esté documentado.
- Exista evidencia verificable.
- Se hayan registrado los resultados de las pruebas correspondientes.
- Se hayan documentado limitaciones y riesgos.
- Los archivos estén guardados en el repositorio.

## 6. Seguimiento

El backlog se actualizará durante el desarrollo del proyecto. Las actividades podrán cambiar de prioridad cuando aparezcan restricciones técnicas, problemas de disponibilidad o limitaciones presupuestarias.

## 7. Conclusión

El backlog permite organizar el trabajo de Campus Continuo y establecer una ruta de implementación verificable, manteniendo como prioridad la infraestructura reproducible, la seguridad, la integración y la continuidad operativa.
