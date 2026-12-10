import os
import json
import uuid
import logging

import azure.functions as func
from azure.servicebus import ServiceBusClient, ServiceBusMessage

app = func.FunctionApp(
    http_auth_level=func.AuthLevel.FUNCTION
)

@app.route(
    route="solicitudes",
    methods=["POST"]
)
def crear_solicitud(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Solicitud HTTP recibida.")

    try:
        datos = req.get_json()
    except ValueError:
        return func.HttpResponse(
            json.dumps({"error": "El cuerpo debe contener JSON válido"}),
            status_code=400,
            mimetype="application/json"
        )

    tipo = datos.get("tipo")

    if not isinstance(tipo, str) or not tipo.strip():
        return func.HttpResponse(
            json.dumps({"error": "El campo tipo es obligatorio"}),
            status_code=400,
            mimetype="application/json"
        )

    folio = f"CC-{uuid.uuid4().hex[:8].upper()}"

    solicitud = {
        "folio": folio,
        "estado": "Recibida",
        "tipo": tipo.strip()
    }

    connection = os.environ.get("SERVICEBUS_CONNECTION")

    if not connection:
        return func.HttpResponse(
            json.dumps({"error": "Servicio de mensajería no configurado"}),
            status_code=500,
            mimetype="application/json"
        )

    try:
        with ServiceBusClient.from_connection_string(connection) as client:
            with client.get_queue_sender(
                queue_name="cola-solicitudes"
            ) as sender:
                mensaje = ServiceBusMessage(
                    json.dumps(solicitud)
                )
                sender.send_messages(mensaje)

        logging.info("Solicitud enviada. Folio: %s", folio)

        return func.HttpResponse(
            json.dumps(solicitud),
            status_code=202,
            mimetype="application/json"
        )

    except Exception:
        logging.exception("Error enviando solicitud a Service Bus")
        return func.HttpResponse(
            json.dumps({"error": "No fue posible registrar la solicitud"}),
            status_code=503,
            mimetype="application/json"
        )
