import json
import os
import boto3
import base64
import hashlib
from datetime import datetime, timezone

s3_client = boto3.client('s3')
kms_client = boto3.client('kms')


def handler(event, context):
    """
    Firma digital de documentos jurisdiccionales usando KMS.

    Recibe un evento con document_key y bucket_name,
    obtiene el documento de S3, calcula el digest SHA-256,
    y firma con KMS usando RSASSA_PKCS1_V1_5_SHA_256.
    """
    try:
        document_key = event.get('document_key')
        bucket_name = event.get('bucket_name')

        if not document_key or not bucket_name:
            return {
                'statusCode': 400,
                'body': json.dumps({
                    'error': 'Se requieren document_key y bucket_name'
                })
            }

        kms_key_id = os.environ.get('KMS_KEY_ID')
        if not kms_key_id:
            return {
                'statusCode': 500,
                'body': json.dumps({
                    'error': 'Variable de entorno KMS_KEY_ID no configurada'
                })
            }

        # Obtener el documento de S3
        response = s3_client.get_object(
            Bucket=bucket_name,
            Key=document_key
        )
        document_content = response['Body'].read()

        # Calcular digest SHA-256 del documento
        digest = hashlib.sha256(document_content).digest()

        # Firmar el digest con KMS
        sign_response = kms_client.sign(
            KeyId=kms_key_id,
            Message=digest,
            MessageType='DIGEST',
            SigningAlgorithm='RSASSA_PKCS1_V1_5_SHA_256'
        )

        signature = base64.b64encode(sign_response['Signature']).decode('utf-8')
        timestamp = datetime.now(timezone.utc).isoformat()

        return {
            'statusCode': 200,
            'body': json.dumps({
                'signature': signature,
                'timestamp': timestamp,
                'key_id': kms_key_id,
                'document_key': document_key
            })
        }

    except s3_client.exceptions.NoSuchKey:
        return {
            'statusCode': 404,
            'body': json.dumps({
                'error': f'Documento no encontrado: {document_key}'
            })
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({
                'error': f'Error al firmar documento: {str(e)}'
            })
        }
