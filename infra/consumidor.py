import os
import json
from datetime import datetime, timezone

from azure.identity import DefaultAzureCredential
from azure.servicebus import ServiceBusClient
from azure.data.tables import TableClient, UpdateMode

# Configuración
SERVICEBUS_CONNECTION = os.environ["SERVICEBUS_CONNECTION"]
QUEUE_NAME = "cola-solicitudes"
STORAGE_ACCOUNT = "cca4ne3jcgsfwjw"
TABLE_NAME = "solicitudes"

# Autenticación de Table Storage
credential = DefaultAzureCredential()
table_endpoint = f"https://{STORAGE_ACCOUNT}.table.core.windows.net"

table = TableClient(
    endpoint=table_endpoint,
    table_name=TABLE_NAME,
    credential=credential
)

# Consumir mensajes de Service Bus
with ServiceBusClient.from_connection_string(
    SERVICEBUS_CONNECTION
) as client:

    with client.get_queue_receiver(
        queue_name=QUEUE_NAME,
        max_wait_time=10
    ) as receiver:

        print("Consumidor iniciado. Esperando mensajes...")

        messages = receiver.receive_messages(
            max_message_count=5,
            max_wait_time=10
        )

        if not messages:
            print("No hay mensajes pendientes.")

        for message in messages:
            try:
                contenido = b"".join(message.body).decode("utf-8")
                solicitud = json.loads(contenido)

                folio = solicitud["folio"]

                entidad = {
                    "PartitionKey": "Campus",
                    "RowKey": folio,
                    "estado": solicitud.get("estado", "Recibida"),
                    "tipo": solicitud.get("tipo", "No especificado"),
                    "fechaProcesamiento": datetime.now(
                        timezone.utc
                    ).isoformat()
                }

                table.upsert_entity(
                    entity=entidad,
                    mode=UpdateMode.REPLACE
                )

                receiver.complete_message(message)
                print(f"Solicitud {folio} guardada y mensaje confirmado.")

            except Exception as error:
                print(f"Error procesando mensaje: {error}")
                receiver.abandon_message(message)

print("Consumidor finalizado.")
