# Evidence Documentation - Real-Time Data Management Service

This directory contains screenshots documenting the deployment and operation of the real-time data management service on AWS.

## Screenshot Sequence

### 01-lambda-producer-setup.png
AWS Lambda function console showing the simplilearn-producer function configuration and code testing interface. Demonstrates the producer Lambda function setup and test event invocation capabilities.

### 02-lambda-consumer-configuration.png
AWS Lambda function console showing the simplilearn-consumer function overview with Kinesis trigger configuration. Shows the event source mapping from the Kinesis stream with batch size 100 and enabled state.

### 03-lambda-consumer-code.png
AWS Lambda function code view showing the simplilearn-consumer implementation with DynamoDB integration. Displays the handler function that processes Kinesis records, decodes data, and stores records in DynamoDB.

### 04-kinesis-stream-monitoring.png
Amazon Kinesis stream monitoring dashboard displaying real-time metrics for the 'simplilearn' data stream including:
- GetRecords throughput (MiB/second)
- GetRecords iterator age
- Latency measurements
- Records count
- Incoming data rate

### 05-dynamodb-table-data.png
DynamoDB table viewer showing the simplilearn-table with stored data records. Displays scan results with attributes including id, canFly, colors, and name fields, demonstrating successful data persistence.

### 06-cloudwatch-logs.png
CloudWatch logs interface showing the log group for the simplilearn-consumer Lambda function. Displays multiple log streams with timestamps from the execution of the consumer function, confirming successful logging and monitoring.

---

**Created:** July 3, 2026  
**Service:** Real-Time Data Management Service on AWS  
**Components:** Lambda (Producer/Consumer), Kinesis Data Streams, DynamoDB, CloudWatch
