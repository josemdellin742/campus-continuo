# Campus Continuo
## Arquitectura de la solución

**Plataforma:** Microsoft Azure  
**Ambiente:** Desarrollo (DEV)  
**Versión:** 1.0  
**Estado:** Diseño propuesto

## 1. Objetivo

Definir la arquitectura lógica de Campus Continuo para recibir solicitudes académicas, generar folios, procesar mensajes de forma asíncrona, almacenar documentos y permitir el seguimiento operativo.

## 2. Diagrama de arquitectura

```mermaid
flowchart TB
    E[Estudiante] -->|HTTPS: solicitud| API[Azure Functions - API HTTP]

    API -->|Genera folio y estado inicial| T[(Azure Table Storage)]
    API -->|Publica mensaje| Q[Azure Service Bus]

    Q -->|Entrega mensaje| C[Azure Functions - Consumidor]

    C -->|Consulta y actualiza estado| T
    C -->|Guarda documento ficticio| B[(Azure Blob Storage)]

    Q -.->|Mensajes fallidos| DLQ[Dead Letter Queue]

    API -.->|Logs y métricas| AI[Application Insights]
    C -.->|Logs y métricas| AI
    AI --> MON[Azure Monitor]
    MON --> AL[Alertas operativas]

    ID[Managed Identity y RBAC] -.-> API
    ID -.-> C
    ID -.-> Q
    ID -.-> T
    ID -.-> B
```

## 3. Descripción de los componentes

| Componente | Función |
|---|---|
| Azure Functions - API | Recibe solicitudes HTTP y genera folios |
| Azure Service Bus | Administra los mensajes pendientes |
| Azure Functions - Consumidor | Procesa las solicitudes recibidas |
| Azure Table Storage | Conserva folios y estados |
| Azure Blob Storage | Almacena documentos ficticios |
| Application Insights | Registra telemetría y errores |
| Azure Monitor | Supervisa métricas y genera alertas |
| Managed Identity | Permite autenticación entre servicios |
| Azure RBAC | Controla permisos de acceso |
| Dead Letter Queue | Conserva mensajes que no pudieron procesarse |

## 4. Flujo de una solicitud

### Fase 1. Recepción síncrona

1. El estudiante envía una solicitud mediante HTTPS.
2. Azure Functions recibe la información.
3. Se genera un folio único.
4. Se registra el estado inicial de la solicitud.
5. Se publica un mensaje en Azure Service Bus.
6. La API devuelve el folio y el estado inicial al estudiante.

### Fase 2. Procesamiento asíncrono

1. El consumidor obtiene el mensaje de la cola.
2. Verifica que el folio no haya sido procesado anteriormente.
3. Procesa la solicitud.
4. Almacena el documento ficticio en Blob Storage.
5. Actualiza el estado del trámite en Table Storage.
6. Confirma el procesamiento del mensaje.

### Fase 3. Manejo de errores

Si ocurre un error durante el procesamiento:

- Se aplican reintentos controlados.
- Se evita procesar dos veces la misma solicitud.
- Los mensajes que agotan los reintentos se envían a DLQ.
- Se registra el error para su investigación.

## 5. Identidad y seguridad

La comunicación entre los componentes utilizará identidades administradas cuando sean compatibles.

Se aplicará Azure RBAC para limitar los permisos de cada servicio.

Se consideran los siguientes controles:

- Acceso mediante HTTPS.
- Principio de mínimo privilegio.
- Prohibición de secretos incrustados en el código.
- Protección del almacenamiento.
- Aplicación de políticas de gobierno mediante Azure Policy.

## 6. Observabilidad

Se propone utilizar Application Insights y Azure Monitor para registrar:

- Solicitudes recibidas.
- Tiempo de respuesta de la API.
- Mensajes pendientes.
- Errores de procesamiento.
- Mensajes enviados a DLQ.
- Trazabilidad mediante folio.

Se definirán al menos tres alertas:

1. Incremento de errores HTTP.
2. Acumulación de mensajes pendientes.
3. Incremento de mensajes enviados a DLQ.

## 7. Continuidad operativa

La arquitectura busca mantener la recepción de solicitudes aunque el consumidor se encuentre temporalmente detenido.

Azure Service Bus conservará los mensajes pendientes hasta que puedan procesarse, sujeto a la configuración de retención y disponibilidad del servicio.

Los objetivos establecidos son:

- RTO: 60 minutos.
- RPO: 15 minutos.

Se documentará un procedimiento de recuperación y se realizarán pruebas para verificar estos objetivos.

## 8. Límites y consideraciones

- Se utilizarán datos ficticios.
- La arquitectura corresponde inicialmente al ambiente de desarrollo.
- Producción será representada mediante parámetros y configuraciones independientes.
- Los servicios deberán validarse según disponibilidad, restricciones de Azure for Students y presupuesto.
- Los tiempos de respuesta y capacidad deberán comprobarse mediante pruebas.

## 9. Conclusión

La arquitectura propuesta separa la recepción de solicitudes de su procesamiento, permitiendo una operación más flexible ante interrupciones.

La combinación de servicios administrados de Azure, infraestructura como código, controles de seguridad y observabilidad permitirá construir una solución reproducible y verificable.
