# Real-time-data-management-service
This project demonstrates a real-time data processing pipeline built with AWS Lambda, Amazon Kinesis Data Streams, and Amazon DynamoDB. A producer Lambda function sends JSON event data to a Kinesis stream, while a consumer Lambda function is triggered by the stream, processes each incoming record, decodes the payload, and stores the data in a DynamoDB table.

## Objective
The objective of this project was to build a serverless real-time data pipeline using AWS services. The producer Lambda publishes records to Kinesis, and the consumer Lambda processes them and stores the results in DynamoDB for downstream use.

## Architecture
The architecture consists of four main components:
1. Producer Lambda function: accepts a JSON test event and sends it to Amazon Kinesis Data Streams.
2. Amazon Kinesis Data Stream: temporarily stores and streams records in real time.
3. Consumer Lambda function: reads records from Kinesis, decodes the base64 payload, converts it to JSON, and writes it to DynamoDB.
4. DynamoDB table: stores the processed data using the id field as the partition key.

![Architecture diagram](realtime-data-management-architecture.png)

## AWS Services Used
The following AWS services were used in this project:
- AWS Lambda was used to run the serverless producer and consumer functions.
- Amazon Kinesis Data Streams was used to handle real-time streaming data.
- Amazon DynamoDB was used as a NoSQL database to store the processed records.
- AWS IAM was used to assign permissions to the Lambda functions.
- Amazon CloudWatch was used to monitor logs and troubleshoot Lambda execution.

## Implementation Summary
A producer Lambda function was created in Python using the boto3 Kinesis client and the put_record method to send JSON data into the simplilearn stream. A consumer Lambda function was then connected to the stream through an event source mapping trigger. It reads incoming records, decodes the payload, converts the data into a Python dictionary, and stores the item in the simplilearn-table DynamoDB table.

The test event contains fields such as id, name, canFly, and colors.

## Testing
The producer Lambda function was tested using a sample JSON event. After the event was executed, the record was sent to Kinesis Data Streams, which invoked the consumer Lambda. The consumer processed the record and inserted it into DynamoDB. The final output was verified by scanning the DynamoDB table and confirming that the item was stored successfully.

## Troubleshooting
During testing, the data was not initially appearing in DynamoDB. The issue was identified as the Kinesis trigger on the consumer Lambda being disabled. After enabling the trigger and retesting the producer Lambda, the consumer function processed the records and wrote them to DynamoDB successfully.

## Conclusion
This project successfully demonstrates a real-time serverless data pipeline on AWS. It shows how Lambda can produce and consume streaming data through Kinesis and store processed records in DynamoDB for real-time event processing, IoT ingestion, and application activity tracking.
