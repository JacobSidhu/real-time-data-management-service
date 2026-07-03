import json
import boto3
import uuid

def lambda_handler(event, context):
    client = boto3.client('kinesis')

    response = client.put_record(
        StreamName='simplilearn',
        Data=json.dumps(event),
        PartitionKey=str(uuid.uuid4())
    )

return response;