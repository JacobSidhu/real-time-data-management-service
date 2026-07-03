# real-time-data-management-service
this project was to build a real-time data processing pipeline using AWS services. A producer Lambda function sends JSON data to an Amazon Kinesis Data Stream. A consumer Lambda function is triggered by the Kinesis stream, processes the incoming record, decodes the payload, and stores the data into an Amazon DynamoDB table.
