import base64
import json
import boto3

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('simplilearn-table')

def lambda_handler(event, context):
    for record in event['Records']:
        # Kinesis data is base64 encoded
        payload = base64.b64decode(record['kinesis']['data']).decode('utf-8')

        # Convert JSON string back to Python dict
        data = json.loads(payload)

        # Insert into DynamoDB
        table.put_item(Item=data)

    return {
        "statusCode": 200,
        "message": "Object successfully stored in DB",
        "records_processed": len(event['Records'])
    }