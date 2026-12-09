# Campus Continuo
## Matriz de requisitos

**Proyecto:** Integrador Unidad III  
**Asignatura:** Computación en la Nube  
**Plataforma:** Microsoft Azure  
**Ambiente:** Desarrollo (DEV)

## 1. Requisitos funcionales

| ID | Requisito | Decisión técnica propuesta | Evidencia esperada | Riesgo |
|---|---|---|---|---|
| RF01 | Recibir solicitudes académicas | API HTTP mediante Azure Functions | Solicitud HTTP exitosa | API no disponible |
| RF02 | Generar un folio único | Identificador único por solicitud | Folio generado | Folios duplicados |
| RF03 | Consultar el estado | Persistencia en Azure Storage | Consulta por folio | Información desactualizada |
| RF04 | Procesar solicitudes de forma asíncrona | Azure Service Bus | Mensaje recibido y procesado | Acumulación de mensajes |
| RF05 | Conservar documentos | Azure Blob Storage | Documento ficticio almacenado | Pérdida de documentos |
| RF06 | Evitar solicitudes duplicadas | Idempotencia y detección de duplicados | Prueba de solicitud repetida | Trámites duplicados |

## 2. Requisitos técnicos y de rendimiento

| ID | Requisito | Decisión técnica propuesta | Evidencia esperada | Riesgo |
|---|---|---|---|---|
| RT01 | Atender 80 solicitudes por hora normalmente | Arquitectura escalable | Prueba de carga | Saturación |
| RT02 | Soportar hasta 1,200 solicitudes por hora | Procesamiento mediante cola | Prueba de carga o simulación documentada | Retrasos |
| RT03 | Responder en menos de 2 segundos en P95 | Separar recepción y procesamiento | Medición de tiempos | Latencia elevada |
| RT04 | Reconstruir el ambiente | Infraestructura como código con Bicep | Despliegue reproducible | Configuración inconsistente |

## 3. Requisitos de seguridad

| ID | Requisito | Decisión técnica propuesta | Evidencia esperada | Riesgo |
|---|---|---|---|---|
| RS01 | No almacenar credenciales en el código | Managed Identity | Revisión del repositorio | Exposición de secretos |
| RS02 | Controlar accesos | Azure RBAC | Asignaciones de roles | Acceso no autorizado |
| RS03 | Aplicar gobierno | Azure Policy | Evidencia de auditoría o bloqueo | Recursos fuera de política |
| RS04 | Identificar recursos | Etiquetas obligatorias | Revisión de etiquetas | Recursos sin propietario |
| RS05 | Proteger información | Datos ficticios y acceso restringido | Revisión de permisos | Exposición de información |

## 4. Requisitos de operación y continuidad

| ID | Requisito | Decisión técnica propuesta | Evidencia esperada | Riesgo |
|---|---|---|---|---|
| RO01 | Tolerar 10 minutos sin consumidor | Azure Service Bus conserva mensajes | Prueba con consumidor detenido | Acumulación de mensajes |
| RO02 | Atender mensajes fallidos | Reintentos y DLQ | Mensaje de prueba en DLQ | Mensajes sin atender |
| RO03 | Reconstruir incidentes | Azure Monitor y registros correlacionados por folio | Consulta de logs | Falta de trazabilidad |
| RC01 | RTO de 60 minutos | Procedimiento documentado de recuperación | Runbook y prueba | Recuperación tardía |
| RC02 | RPO de 15 minutos | Estrategia de respaldo y restauración | Evidencia de recuperación | Pérdida de datos |

## 5. Requisitos económicos

| ID | Requisito | Decisión técnica propuesta | Evidencia esperada | Riesgo |
|---|---|---|---|---|
| RE01 | Presupuesto de producción máximo de $4,500 MXN mensuales | Selección de servicios de bajo costo | Estimación mensual | Sobrecostos |
| RE02 | Controlar incrementos de gasto | Azure Cost Management | Presupuesto y alertas | Consumo inesperado |
| RE03 | Optimizar recursos | Limpieza de recursos de laboratorio | Evidencia de eliminación | Recursos cobrando innecesariamente |

## 6. Conclusión

La matriz permite relacionar las necesidades de Campus Continuo con decisiones técnicas, evidencias verificables y riesgos potenciales.

La arquitectura propuesta busca mantener la recepción de solicitudes independiente de los servicios secundarios, utilizar procesamiento asíncrono y garantizar la trazabilidad de los trámites.

Los requisitos se validarán progresivamente durante la implementación y las pruebas del proyecto.
