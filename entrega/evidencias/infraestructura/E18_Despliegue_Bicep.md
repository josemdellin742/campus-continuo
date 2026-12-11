# E18 - Despliegue de infraestructura con Bicep

## Objetivo
Validar la implementación de infraestructura como código
en Azure mediante una plantilla Bicep.

## Recursos declarados
- Azure Storage Account
- Contenedor documentos
- Tabla solicitudes
- Namespace Service Bus
- Cola cola-solicitudes

## Validaciones realizadas
- Compilación Bicep sin errores ni advertencias.
- Simulación What-If completada.
- Sin eliminaciones de recursos.
- Cola, tabla y contenedor sin cambios.
- Despliegue incremental exitoso.
- Etiquetas verificadas en Storage y Service Bus.

## Resultado
Provisioning State: Succeeded

Ubicación: Mexico Central
Grupo de recursos: rg-campus-continuo-dev

## Conclusión
La infraestructura existente quedó representada y
gestionada mediante código Bicep, conservando
los recursos y sus configuraciones principales.
