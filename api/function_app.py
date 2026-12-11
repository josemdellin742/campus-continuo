import os
import json
import uuid
import hashlib
import logging
import time

from datetime import datetime, timezone, timedelta

import azure.functions as func

from azure.data.tables import TableClient, UpdateMode
from azure.identity import DefaultAzureCredential
from azure.servicebus import ServiceBusClient, ServiceBusMessage
from azure.core import MatchConditions
from azure.core.exceptions import (
    ResourceExistsError,
    ResourceModifiedError
)

# --------------------------------------------------
# CONFIGURACION
# --------------------------------------------------

logging.basicConfig(level=logging.INFO)

app = func.FunctionApp(
    http_auth_level=func.AuthLevel.FUNCTION
)

STORAGE_ACCOUNT = "cca4ne3jcgsfwjw"
TABLE_NAME = "solicitudes"
QUEUE_NAME = "cola-solicitudes"

SERVICEBUS_CONNECTION = os.environ.get("SERVICEBUS_CONNECTION")

credential = DefaultAzureCredential()

table = TableClient(
    endpoint=f"https://{STORAGE_ACCOUNT}.table.core.windows.net",
    table_name=TABLE_NAME,
    credential=credential
)


def respuesta(datos, status_code):
    return func.HttpResponse(
        json.dumps(datos, ensure_ascii=False),
        status_code=status_code,
        mimetype="application/json"
    )


def marcar_error(key_hash):
    try:
        registro = table.get_entity(
            partition_key="Idempotencia",
            row_key=key_hash
        )

        registro["estado"] = "Error"
        registro["fechaActualizacion"] = datetime.now(
            timezone.utc
        ).isoformat()

        table.update_entity(
            entity=registro,
            mode=UpdateMode.MERGE,
            etag=registro.metadata["etag"],
            match_condition=MatchConditions.IfNotModified
        )

    except Exception:
        logging.exception(
            "No fue posible actualizar el estado de error."
        )


# --------------------------------------------------
# API DE SOLICITUDES
# --------------------------------------------------

@app.route(
    route="solicitudes",
    methods=["POST"]
)
def crear_solicitud(req: func.HttpRequest) -> func.HttpResponse:

    inicio = time.perf_counter()

    logging.info("Solicitud HTTP recibida.")

    try:
        # Validar JSON
        try:
            datos = req.get_json()
        except ValueError:
            return respuesta(
                {"error": "El cuerpo debe contener JSON valido."},
                400
            )

        tipo = datos.get("tipo")

        if not isinstance(tipo, str) or not tipo.strip():
            return respuesta(
                {"error": "El campo tipo es obligatorio."},
                400
            )

        tipo = tipo.strip()

        # Validar clave de idempotencia
        idempotency_key = req.headers.get("Idempotency-Key")

        if not idempotency_key:
            return respuesta(
                {"error": "Se requiere el encabezado Idempotency-Key."},
                400
            )

        if len(idempotency_key) > 128:
            return respuesta(
                {"error": "La clave Idempotency-Key excede 128 caracteres."},
                400
            )

        key_hash = hashlib.sha256(
            idempotency_key.encode("utf-8")
        ).hexdigest()

        folio = str(uuid.uuid4()).split("-")[0].upper()
        folio = f"CC-{folio}"

        ahora = datetime.now(timezone.utc)
        lease_until = ahora + timedelta(seconds=60)

        registro_nuevo = {
            "PartitionKey": "Idempotencia",
            "RowKey": key_hash,
            "folio": folio,
            "tipo": tipo,
            "estado": "Enviando",
            "leaseUntil": lease_until.isoformat(),
            "fechaCreacion": ahora.isoformat()
        }

        # Crear registro de idempotencia
        try:
            table.create_entity(entity=registro_nuevo)

        except ResourceExistsError:

            registro = table.get_entity(
                partition_key="Idempotencia",
                row_key=key_hash
            )

            if registro.get("tipo") != tipo:
                return respuesta(
                    {
                        "error": (
                            "La clave Idempotency-Key ya fue "
                            "utilizada con otro tipo de solicitud."
                        )
                    },
                    409
                )

            folio = registro["folio"]
            estado = registro.get("estado")

            if estado == "Recibida":
                return respuesta(
                    {
                        "folio": folio,
                        "estado": "Recibida",
                        "mensaje": "Solicitud previamente registrada."
                    },
                    200
                )

            lease_texto = registro.get("leaseUntil", "")

            try:
                lease_actual = datetime.fromisoformat(
                    lease_texto
                )
            except (ValueError, TypeError):
                lease_actual = datetime.min.replace(
                    tzinfo=timezone.utc
                )

            if estado == "Enviando" and lease_actual > ahora:
                return respuesta(
                    {
                        "folio": folio,
                        "estado": "Enviando",
                        "mensaje": "La solicitud se encuentra en proceso."
                    },
                    409
                )

            # Reintentar si el registro anterior fallo
            # o si el tiempo de bloqueo ya vencio.
            registro["estado"] = "Enviando"
            registro["leaseUntil"] = lease_until.isoformat()

            table.update_entity(
                entity=registro,
                mode=UpdateMode.MERGE,
                etag=registro.metadata["etag"],
                match_condition=MatchConditions.IfNotModified
            )

        # Preparar mensaje
        mensaje = {
            "folio": folio,
            "tipo": tipo,
            "estado": "Recibida",
            "fechaRecepcion": ahora.isoformat()
        }

        if not SERVICEBUS_CONNECTION:
            marcar_error(key_hash)

            logging.error(
                "No existe SERVICEBUS_CONNECTION."
            )

            return respuesta(
                {"error": "Servicio de mensajeria no configurado."},
                503
            )

        # Enviar a Service Bus
        with ServiceBusClient.from_connection_string(
            SERVICEBUS_CONNECTION
        ) as cliente:

            with cliente.get_queue_sender(
                queue_name=QUEUE_NAME
            ) as emisor:

                mensaje_sb = ServiceBusMessage(
                    json.dumps(mensaje, ensure_ascii=False),
                    message_id=key_hash
                )

                emisor.send_messages(mensaje_sb)

        # Actualizar estado despues del envio
        try:
            registro = table.get_entity(
                partition_key="Idempotencia",
                row_key=key_hash
            )

            registro["estado"] = "Recibida"
            registro["fechaActualizacion"] = datetime.now(
                timezone.utc
            ).isoformat()

            table.update_entity(
                entity=registro,
                mode=UpdateMode.MERGE,
                etag=registro.metadata["etag"],
                match_condition=MatchConditions.IfNotModified
            )

        except Exception:
            # El mensaje ya fue aceptado por Service Bus.
            # No marcar como Error para evitar un reintento inmediato.
            logging.exception(
                "Mensaje enviado, pero fallo la actualizacion de Table Storage."
            )

        duracion_ms = round(
            (time.perf_counter() - inicio) * 1000,
            2
        )

        logging.info(
            "Solicitud aceptada. folio=%s tipo=%s duracion_ms=%s",
            folio,
            tipo,
            duracion_ms
        )

        return respuesta(
            {
                "folio": folio,
                "estado": "Recibida",
                "mensaje": "Solicitud recibida correctamente.",
                "duracion_ms": duracion_ms
            },
            202
        )

    except ResourceModifiedError:
        logging.warning(
            "Conflicto de concurrencia al procesar la solicitud."
        )

        return respuesta(
            {"error": "La solicitud esta siendo procesada. Intenta nuevamente."},
            409
        )

    except Exception:
        logging.exception(
            "Error procesando solicitud."
        )

        try:
            if "key_hash" in locals():
                marcar_error(key_hash)
        except Exception:
            logging.exception("Error adicional al registrar el fallo.")

        return respuesta(
            {"error": "No fue posible procesar la solicitud."},
            500
        )
