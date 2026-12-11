# E16 - Prueba de continuidad y recuperación

## Objetivo
Validar que Service Bus conserva los mensajes cuando
el consumidor no está disponible y permite procesarlos
cuando el consumidor vuelve a ejecutarse.

## Procedimiento
1. Se detuvo el consumidor.
2. Se envió una solicitud mediante la API.
3. La API respondió HTTP 202 Accepted.
4. Se verificó que existía 1 mensaje activo en Service Bus.
5. Se inició nuevamente el consumidor.
6. El consumidor guardó la solicitud y confirmó el mensaje.
7. Se verificó que los mensajes activos regresaron a 0.

## Resultado
Prueba exitosa.

Folio: CC-465FC725
Mensajes activos finales: 0
Mensajes en Dead Letter Queue: 1

## Conclusión
Service Bus conservó el mensaje durante la interrupción
del consumidor y permitió su procesamiento posterior.
