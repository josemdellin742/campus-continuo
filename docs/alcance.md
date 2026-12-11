Campus Continuo
Documento de alcance

Asignatura: Computación en la Nube  
Proyecto: Integrador Unidad III  
Plataforma: Microsoft Azure  
Ambiente: Desarrollo (DEV)

1. Introducción

Campus Continuo es una propuesta de plataforma académica en la nube diseñada para recibir solicitudes de estudiantes, almacenar documentos y permitir el seguimiento de su procesamiento.

La solución busca garantizar que las solicitudes sean recibidas correctamente, incluso cuando algunos servicios secundarios presenten interrupciones.

2. Objetivo general

Diseñar e implementar una solución mínima en Microsoft Azure que permita recibir, almacenar, procesar y consultar solicitudes académicas mediante una arquitectura reproducible, segura, observable y con control de costos.

3. Alcance del proyecto

La solución contempla:

- Recepción de solicitudes mediante una API HTTP.
- Generación de un folio único por solicitud.
- Almacenamiento del estado de cada trámite.
- Almacenamiento de documentos ficticios.
- Procesamiento asíncrono mediante una cola de mensajes.
- Prevención de solicitudes duplicadas.
- Registro de errores y mensajes fallidos.
- Monitoreo y generación de alertas.
- Automatización de infraestructura mediante Bicep.
- Implementación de controles de seguridad y gobierno.

4. Actores del sistema

| Actor | Responsabilidad |
|---|---|
| Estudiante | Envía solicitudes y consulta su folio |
| Control escolar | Consulta y supervisa los trámites |
| Servicio de procesamiento | Valida solicitudes y documentos |
| Servicio de notificaciones | Envía confirmaciones |
| Administrador | Supervisa infraestructura y operación |

5. Requisitos principales

Funcionales
- RF01: Recibir solicitudes académicas.
- RF02: Generar un folio único.
- RF03: Consultar el estado de una solicitud.
- RF04: Procesar solicitudes mediante una cola.
- RF05: Registrar errores de procesamiento.

No funcionales
- RNF01: Tiempo de recepción inferior a 2 segundos en percentil 95.
- RNF02: Soportar picos de 1,200 solicitudes por hora.
- RNF03: Evitar la pérdida de solicitudes durante interrupciones.
- RNF04: Evitar trámites duplicados.
- RNF05: Reconstruir el ambiente desde el repositorio.

Seguridad
- Utilizar identidades administradas.
- Aplicar permisos mediante RBAC.
- Evitar credenciales dentro del código.
- Aplicar políticas y etiquetas de gobierno.

Continuidad
- RTO objetivo: 60 minutos.
- RPO objetivo: 15 minutos.
- Tolerar la detención del consumidor durante 10 minutos.

Costos
- Presupuesto estimado de producción: máximo $4,500 MXN mensuales.

6. Fuera del alcance

- Despliegue de un ambiente productivo real.
- Uso de información personal de estudiantes reales.
- Integración con sistemas académicos externos reales.
- Implementación de servicios comerciales de notificación.

7. Supuestos

- Se utilizará una suscripción Azure for Students para el ambiente de desarrollo.
- Se utilizarán datos ficticios.
- Producción será representada mediante parámetros, validaciones y simulaciones.
- Los servicios se seleccionarán considerando disponibilidad y costos.

8. Resultado esperado

Obtener una solución mínima demostrable, documentada y reproducible, que permita verificar los requisitos funcionales, técnicos, de seguridad, operación, continuidad y costos.
