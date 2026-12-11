# Bitácora de contribuciones individuales
## Proyecto integrador: Campus Continuo

**Alumno:** José Ángel Medellín Martínez  
**Matrícula:** 32473  
**Asignatura:** Computación en la Nube  
**Unidad:** III  
**Modalidad:** Desarrollo individual  
**Plataforma:** Microsoft Azure  
**Periodo:** Diciembre de 2026

---

## 1. Planeación y análisis

- Revisión del caso Campus Continuo y sus necesidades.
- Identificación de requisitos funcionales, técnicos, de seguridad, operación, continuidad y costos.
- Definición del alcance del ambiente de desarrollo.
- Elaboración de documentación de requisitos, alcance y arquitectura.

## 2. Preparación de infraestructura en Azure

- Creación y configuración del grupo de recursos.
- Configuración de Azure Storage.
- Creación de la tabla solicitudes y del contenedor documentos.
- Creación del namespace de Azure Service Bus.
- Configuración de la cola cola-solicitudes.
- Configuración de reglas SAS para envío y recepción de mensajes.
- Preparación de Application Insights y Log Analytics.

## 3. Desarrollo e integración

- Desarrollo de la API HTTP utilizando Python y Azure Functions Core Tools.
- Implementación de generación de folios.
- Implementación de persistencia en Azure Table Storage.
- Implementación de control de idempotencia mediante Idempotency-Key.
- Integración de la API con Azure Service Bus.
- Desarrollo del consumidor Python para procesar mensajes y actualizar estados.

## 4. Pruebas funcionales

- Prueba de recepción de solicitudes con respuesta HTTP 202.
- Prueba de repetición de solicitudes con respuesta HTTP 200.
- Prueba de conflicto por clave de idempotencia con respuesta HTTP 409.
- Verificación de persistencia de folios y estados.
- Prueba de procesamiento de mensajes mediante el consumidor.
- Prueba de recuperación después de detener temporalmente el consumidor.
- Prueba de mensajes fallidos y Dead Letter Queue.

## 5. Monitoreo y seguridad

- Configuración de Application Insights.
- Configuración de alertas mediante Azure Monitor.
- Revisión de métricas de solicitudes y tiempos de respuesta.
- Configuración de permisos SAS para Service Bus.
- Uso de identidad de Azure para acceso a Table Storage.
- Revisión de políticas de regiones disponibles en la suscripción.

## 6. Infraestructura como código y automatización

- Elaboración del archivo infra/main.bicep.
- Compilación y validación de la plantilla Bicep.
- Integración del proyecto con GitHub.
- Creación del workflow de GitHub Actions.
- Validación automática de sintaxis Python y compilación Bicep.
- Verificación de una ejecución exitosa del pipeline.

## 7. Documentación y entrega

- Elaboración de documentos técnicos y diagramas.
- Organización de evidencias de implementación y pruebas.
- Preparación de la presentación de ocho diapositivas.
- Grabación del video individual de exposición con duración de seis minutos.
- Documentación del enlace del video en el repositorio.
- Preparación de la bitácora de contribuciones.

## 8. Limitaciones y trabajo futuro

- Desplegar la API y el consumidor como servicios administrados en Azure.
- Completar y demostrar la integración funcional con Blob Storage.
- Configurar notificaciones de alertas mediante un grupo de acciones.
- Ejecutar pruebas de carga para validar capacidad y percentil P95.
- Completar pruebas cuantitativas de RTO y RPO.
- Validar el costo mensual estimado para producción.

---

## Declaración de contribución

Las actividades descritas en esta bitácora corresponden al trabajo individual realizado para el desarrollo, configuración, pruebas, documentación y preparación de la entrega del proyecto Campus Continuo.

