# Flujo de procesamiento de solicitudes - Campus Continuo

```mermaid
flowchart TD
    A["Estudiante envía solicitud"] --> B["API recibe POST /solicitudes"]
    B --> C{"¿Incluye Idempotency-Key?"}
    C -->|No| D["Rechazar solicitud"]
    C -->|Sí| E["Consultar idempotencia"]
    E --> F{"¿La clave existe?"}
    F -->|Mismo tipo y procesada| G["HTTP 200: devolver folio existente"]
    F -->|En proceso o tipo diferente| H["HTTP 409: conflicto"]
    F -->|No existe| J["Generar folio"]
    J --> K["Guardar en Table Storage"]
    K --> L["Publicar mensaje en Service Bus"]
    L --> M["HTTP 202: solicitud aceptada"]
    M --> N["Consumidor recibe mensaje"]
    N --> O["Procesar solicitud"]
    O --> P["Actualizar Table Storage"]
    P --> Q["Confirmar mensaje"]
    O --> R{"¿Ocurrió un error?"}
    R -->|Sí| S["Reintentar"]
    S --> T{"¿Se agotaron los intentos?"}
    T -->|No| O
    T -->|Sí| U["Enviar a DLQ"]
    Q --> V["Fin"]
    G --> V
    H --> V
    D --> V
    U --> V
