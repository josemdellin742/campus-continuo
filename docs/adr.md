# Campus Continuo
# Architecture Decision Records (ADR)

**Proyecto:** Integrador Unidad III  
**Plataforma:** Microsoft Azure  
**Ambiente:** Desarrollo (DEV)  
**Estado:** Decisiones propuestas

---

# ADR-001: Arquitectura de recepción y procesamiento

## Contexto
El sistema Campus Continuo debe recibir solicitudes académicas y generar un folio inmediatamente. El procesamiento completo puede tardar y no debe bloquear la recepción de nuevas solicitudes.

## Alternativas
- Procesar toda la solicitud de manera síncrona.
- Utilizar una arquitectura de procesamiento asíncrono.
- Utilizar una arquitectura híbrida.

## Decisión
Se selecciona una arquitectura híbrida. Azure Functions recibirá las solicitudes mediante HTTP, generará un folio y registrará el estado inicial. Posteriormente enviará un mensaje a Azure Service Bus para su procesamiento asíncrono.

## Consecuencias
- La recepción queda separada del procesamiento.
- Se mejora la tolerancia ante interrupciones de servicios secundarios.
- Se requiere administrar mensajes pendientes y errores de procesamiento.

---

# ADR-002: Servicio de mensajería

## Contexto
El sistema debe soportar incrementos de solicitudes y continuar funcionando aunque el consumidor se encuentre detenido temporalmente.

## Alternativas
- Procesamiento directo entre servicios.
- Azure Storage Queue.
- Azure Service Bus.

## Decisión
Se propone Azure Service Bus para administrar la cola de solicitudes, utilizando mecanismos de reintentos, detección de duplicados o idempotencia y Dead Letter Queue (DLQ).

## Consecuencias
- Los mensajes pueden permanecer pendientes durante interrupciones del consumidor.
- Se facilita el manejo de mensajes fallidos.
- Se agrega un servicio que requiere configuración y control de costos.

---

# ADR-003: Almacenamiento de datos y documentos

## Contexto
Campus Continuo necesita conservar el estado de los trámites y almacenar documentos ficticios asociados a cada solicitud.

## Alternativas
- Utilizar una base de datos relacional y almacenamiento independiente.
- Guardar toda la información en archivos.
- Utilizar exclusivamente una base de datos.

## Decisión
Se propone Azure Storage Account con Blob Storage para conservar documentos ficticios y Azure Table Storage para registrar folios, estados y datos básicos de seguimiento.

## Consecuencias
- Se separan los documentos de los datos de seguimiento.
- Se utiliza almacenamiento administrado por Azure.
- Se deben controlar permisos, respaldos y consistencia entre registros y documentos.

---

# ADR-004: Seguridad e identidad

## Contexto
La plataforma debe proteger los recursos, evitar credenciales incrustadas en el código y limitar el acceso de los servicios.

## Alternativas
- Utilizar credenciales almacenadas en archivos de configuración.
- Utilizar claves de acceso compartidas.
- Utilizar identidades administradas y Azure RBAC.

## Decisión
Se selecciona Managed Identity para la autenticación entre servicios compatibles y Azure RBAC para asignar permisos de mínimo privilegio.

También se propone Azure Policy para controlar etiquetas, regiones permitidas y exposición pública.

## Consecuencias
- Se reduce la exposición de credenciales.
- Los permisos pueden administrarse centralmente.
- Es necesario configurar correctamente las asignaciones de roles y las políticas.

---

# ADR-005: Infraestructura como código y ambientes

## Contexto
La infraestructura debe poder reproducirse y mantener configuraciones separadas para desarrollo y producción simulada.

## Alternativas
- Crear todos los recursos manualmente desde Azure Portal.
- Utilizar plantillas ARM.
- Utilizar módulos Bicep con archivos de parámetros.

## Decisión
Se selecciona Bicep para definir la infraestructura mediante módulos reutilizables y archivos de parámetros independientes para cada ambiente.

Se propone un pipeline con validación, lint, what-if, revisión humana y despliegue controlado.

## Consecuencias
- Se mejora la reproducibilidad.
- Se facilita identificar cambios antes del despliegue.
- Se requiere mantener los módulos y parámetros actualizados.
- Los cambios sensibles deben detenerse hasta contar con aprobación.

---

# Conclusión

Las cinco decisiones establecen las bases técnicas de Campus Continuo.

La arquitectura seleccionada busca separar responsabilidades, facilitar el procesamiento asíncrono, proteger la información y permitir la reproducción de infraestructura.

Las decisiones podrán actualizarse mediante nuevas versiones de ADR cuando cambien los requisitos o las restricciones del proyecto.
