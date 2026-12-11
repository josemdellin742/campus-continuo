# Arquitectura implementada - Campus Continuo

## Ambiente
Desarrollo (DEV), Microsoft Azure.

## Componentes
- API HTTP ejecutada desde Cloud Shell.
- Azure Table Storage: tabla solicitudes.
- Azure Service Bus: cola-solicitudes.
- Consumidor Python ejecutado desde Cloud Shell.
- Dead Letter Queue.
- Application Insights.
- Azure Monitor y alertas.
- Azure Blob Storage: contenedor documentos provisionado, sin integración funcional demostrada.

## Flujo
1. El cliente envía una solicitud a la API.
2. La API registra el folio y estado en Table Storage.
3. La API publica un mensaje en Service Bus.
4. El consumidor obtiene el mensaje.
5. El consumidor actualiza el estado en Table Storage.
6. El mensaje se confirma después del procesamiento.
7. Los mensajes que agotan sus reintentos pueden llegar a DLQ.
8. Application Insights recibe telemetría y Azure Monitor supervisa métricas.

## Seguridad implementada
- Azure Table Storage: autenticación mediante identidad de Azure en el entorno de ejecución.
- Service Bus: SAS con permisos Send para la API y Listen para el consumidor.

## Limitaciones
- La API y el consumidor se ejecutaron desde Cloud Shell; no se desplegó una Function App en Azure.
- No se demostró integración funcional con Blob Storage.
- Las alertas están configuradas, pero no se comprobó un grupo de acciones para notificaciones por correo.
- Los objetivos de rendimiento y continuidad requieren pruebas adicionales.
