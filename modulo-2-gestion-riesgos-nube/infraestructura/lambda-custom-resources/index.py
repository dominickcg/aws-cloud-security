"""
Lambda de Custom Resources para la plantilla del instructor.

Soporta las siguientes operaciones (determinadas por ResourceProperties.ResourceType):
- InspectorEnabler: Habilita Amazon Inspector para EC2 y Lambda.
- MacieAutomatedDiscovery: Habilita el descubrimiento automatico de datos sensibles en Macie.
- GuardDutySampleFindings: Genera sample findings en GuardDuty.
- S3DataUploader: Copia objetos de un prefijo fuente a un bucket de staging.

Todas las operaciones son idempotentes y envian respuesta SUCCESS/FAILED a CloudFormation.
Las operaciones Delete son no-op (envian SUCCESS inmediatamente).
"""

import json
import logging
import urllib.request
import boto3

logger = logging.getLogger()
logger.setLevel(logging.INFO)

SUCCESS = "SUCCESS"
FAILED = "FAILED"


def cfn_send_response(event, context, status, reason="", data=None, physical_resource_id=None):
    """Envia la respuesta a la URL pre-firmada de CloudFormation."""
    response_body = {
        "Status": status,
        "Reason": reason or f"Ver logs en CloudWatch: {context.log_group_name}/{context.log_stream_name}",
        "PhysicalResourceId": physical_resource_id or context.log_stream_name,
        "StackId": event.get("StackId", ""),
        "RequestId": event.get("RequestId", ""),
        "LogicalResourceId": event.get("LogicalResourceId", ""),
        "NoEcho": False,
        "Data": data or {},
    }

    json_body = json.dumps(response_body).encode("utf-8")
    response_url = event.get("ResponseURL", "")

    if not response_url:
        logger.warning("No se encontro ResponseURL en el evento. Omitiendo envio de respuesta.")
        return

    try:
        req = urllib.request.Request(
            response_url,
            data=json_body,
            headers={"Content-Type": ""},
            method="PUT",
        )
        with urllib.request.urlopen(req) as resp:
            logger.info("Respuesta enviada a CloudFormation: %s %s", resp.status, resp.reason)
    except Exception as e:
        logger.error("Error al enviar respuesta a CloudFormation: %s", str(e))



def handle_inspector_enabler(event):
    """Habilita Amazon Inspector para EC2 y Lambda. Idempotente."""
    account_id = boto3.client("sts").get_caller_identity()["Account"]
    client = boto3.client("inspector2")

    try:
        client.enable(
            resourceTypes=[
                {
                    "accountId": account_id,
                    "resourceTypes": ["EC2", "LAMBDA"],
                }
            ]
        )
        logger.info("Inspector habilitado para EC2 y Lambda en la cuenta %s", account_id)
        return SUCCESS, "Inspector habilitado exitosamente"
    except client.exceptions.ConflictException:
        logger.info("Inspector ya estaba habilitado. Operacion idempotente exitosa.")
        return SUCCESS, "Inspector ya estaba habilitado"
    except Exception as e:
        error_msg = str(e)
        if "already enabled" in error_msg.lower():
            logger.info("Inspector ya estaba habilitado. Operacion idempotente exitosa.")
            return SUCCESS, "Inspector ya estaba habilitado"
        logger.error("Error al habilitar Inspector: %s", error_msg)
        return FAILED, f"Error al habilitar Inspector: {error_msg}"


def handle_macie_automated_discovery(event):
    """Habilita el descubrimiento automatico de datos sensibles en Macie. Idempotente."""
    client = boto3.client("macie2")

    try:
        client.update_automated_discovery_configuration(
            status="ENABLED",
            autoEnableOrganizationMembers="NONE",
        )
        logger.info("Macie automated discovery habilitado exitosamente.")
        return SUCCESS, "Macie automated discovery habilitado"
    except client.exceptions.ConflictException:
        logger.info("Macie automated discovery ya estaba habilitado. Operacion idempotente exitosa.")
        return SUCCESS, "Macie automated discovery ya estaba habilitado"
    except Exception as e:
        error_msg = str(e)
        if "already enabled" in error_msg.lower() or "already configured" in error_msg.lower():
            logger.info("Macie automated discovery ya estaba habilitado. Operacion idempotente exitosa.")
            return SUCCESS, "Macie automated discovery ya estaba habilitado"
        logger.error("Error al habilitar Macie automated discovery: %s", error_msg)
        return FAILED, f"Error al habilitar Macie automated discovery: {error_msg}"


def handle_guardduty_sample_findings(event):
    """Genera sample findings en GuardDuty. Idempotente por naturaleza."""
    client = boto3.client("guardduty")

    try:
        detectors = client.list_detectors()
        detector_ids = detectors.get("DetectorIds", [])

        if not detector_ids:
            return FAILED, "No se encontro ningun detector de GuardDuty activo"

        detector_id = detector_ids[0]
        logger.info("Detector de GuardDuty encontrado: %s", detector_id)

        client.create_sample_findings(
            DetectorId=detector_id,
            FindingTypes=[
                "Recon:EC2/PortProbeUnprotectedPort",
                "UnauthorizedAccess:EC2/SSHBruteForce",
                "Trojan:EC2/DNSDataExfiltration",
            ],
        )
        logger.info("Sample findings generados exitosamente en GuardDuty.")
        return SUCCESS, "Sample findings generados en GuardDuty"
    except Exception as e:
        logger.error("Error al generar sample findings en GuardDuty: %s", str(e))
        return FAILED, f"Error al generar sample findings: {str(e)}"


def handle_s3_data_uploader(event):
    """Copia objetos de un prefijo fuente a un bucket de staging. Idempotente."""
    properties = event.get("ResourceProperties", {})
    staging_bucket = properties.get("StagingBucketName", "")
    source_prefix = properties.get("SourcePrefix", "")

    if not staging_bucket:
        return FAILED, "StagingBucketName no proporcionado en las propiedades"

    s3 = boto3.client("s3")

    try:
        # Listar objetos en el prefijo fuente del mismo bucket
        response = s3.list_objects_v2(Bucket=staging_bucket, Prefix=source_prefix)
        objects = response.get("Contents", [])

        if not objects:
            logger.info("No se encontraron objetos en %s/%s. Nada que copiar.", staging_bucket, source_prefix)
            return SUCCESS, "No se encontraron objetos para copiar"

        copied = 0
        for obj in objects:
            key = obj["Key"]
            # Verificar si el objeto ya existe antes de copiar
            try:
                s3.head_object(Bucket=staging_bucket, Key=key)
                logger.info("Objeto %s ya existe. Omitiendo.", key)
                copied += 1
            except s3.exceptions.ClientError:
                # El objeto no existe, copiar
                copy_source = {"Bucket": staging_bucket, "Key": key}
                s3.copy_object(
                    Bucket=staging_bucket,
                    CopySource=copy_source,
                    Key=key,
                )
                copied += 1
                logger.info("Objeto copiado: %s", key)

        logger.info("Operacion completada: %d objetos procesados.", copied)
        return SUCCESS, f"{copied} objetos procesados exitosamente"
    except Exception as e:
        logger.error("Error al copiar datos a S3: %s", str(e))
        return FAILED, f"Error al copiar datos a S3: {str(e)}"


# Mapa de operaciones soportadas
OPERATIONS = {
    "InspectorEnabler": handle_inspector_enabler,
    "MacieAutomatedDiscovery": handle_macie_automated_discovery,
    "GuardDutySampleFindings": handle_guardduty_sample_findings,
    "S3DataUploader": handle_s3_data_uploader,
}


def handler(event, context):
    """Handler principal de la Lambda de Custom Resources."""
    logger.info("Evento recibido: %s", json.dumps(event))

    request_type = event.get("RequestType", "")
    properties = event.get("ResourceProperties", {})
    resource_type = properties.get("ResourceType", "")

    # Las operaciones Delete son no-op: enviar SUCCESS inmediatamente
    if request_type == "Delete":
        logger.info("Operacion Delete para %s. Enviando SUCCESS (no-op).", resource_type)
        cfn_send_response(event, context, SUCCESS, f"Delete no-op para {resource_type}")
        return

    # Validar que el ResourceType es soportado
    if resource_type not in OPERATIONS:
        reason = f"ResourceType no soportado: {resource_type}. Tipos validos: {list(OPERATIONS.keys())}"
        logger.error(reason)
        cfn_send_response(event, context, FAILED, reason)
        return

    # Ejecutar la operacion correspondiente
    try:
        operation = OPERATIONS[resource_type]
        status, reason = operation(event)
        cfn_send_response(event, context, status, reason)
    except Exception as e:
        reason = f"Error inesperado en {resource_type}: {str(e)}"
        logger.error(reason)
        cfn_send_response(event, context, FAILED, reason)
