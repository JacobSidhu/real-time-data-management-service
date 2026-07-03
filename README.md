# Real-time-data-management-service
This project was built to demonstrate a real-time data processing pipeline using AWS services. A producer Lambda function sends JSON data to an Amazon Kinesis data stream, while a consumer Lambda function is triggered by the stream, processes each incoming record, decodes the payload, and stores the data in an Amazon DynamoDB table.

## Architecture
The architecture consists of a producer Lambda publishing events to Amazon Kinesis Data Streams, a consumer Lambda processing those events, and DynamoDB storing the processed records for downstream use.

![Architecture diagram](realtime-data-management-architecture.png)
