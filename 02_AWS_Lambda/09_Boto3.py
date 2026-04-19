'''
🐍 AWS Boto3 — Detailed Short Notes

🔹 What is Boto3?
Boto3 is the official AWS SDK (Software Development Kit) for Python.
It allows you to interact with AWS services (S3, Lambda, DynamoDB, SQS, SNS, etc.)
programmatically instead of using the AWS Console.

👉 Think:
Boto3 = "Python interface to AWS services"

---

🔹 Why Boto3 is Important:

- Automates cloud operations
- Used inside AWS Lambda functions
- Essential for backend systems and AI agents
- Enables infrastructure + application logic via code

---

🔹 Core Concepts:

1️⃣ Client (Low-level API)
- Direct mapping to AWS service APIs
- More control, verbose

Example:
import boto3
s3 = boto3.client('s3')

2️⃣ Resource (High-level API)
- Object-oriented abstraction
- Easier to use

Example:
s3 = boto3.resource('s3')

👉 Use client for production precision, resource for simplicity

---

🔹 Authentication:

Handled via:
- IAM roles (recommended, especially in Lambda)
- AWS CLI config (~/.aws/credentials)
- Environment variables

👉 Avoid hardcoding keys in code

---

🔹 Common Operations:

📦 1. S3 (Upload file)

import boto3
s3 = boto3.client('s3')

s3.upload_file('file.txt', 'my-bucket', 'file.txt')

---

⚡ 2. Lambda (Invoke another function)

lambda_client = boto3.client('lambda')

response = lambda_client.invoke(
    FunctionName='my-function',
    Payload=b'{"key": "value"}'
)

---

📬 3. SQS (Send message to queue)

sqs = boto3.client('sqs')

sqs.send_message(
    QueueUrl='QUEUE_URL',
    MessageBody='Hello'
)

---

🔔 4. SNS (Publish message)

sns = boto3.client('sns')

sns.publish(
    TopicArn='TOPIC_ARN',
    Message='Notification message'
)

---

🗄️ 5. DynamoDB (Insert item)

dynamodb = boto3.client('dynamodb')

dynamodb.put_item(
    TableName='Users',
    Item={
        'id': {'S': '123'},
        'name': {'S': 'John'}
    }
)

---

🔄 Where Boto3 Fits in Architecture:

User → API Gateway → Lambda → Boto3 → AWS Services

👉 Boto3 acts as the communication layer between your code and AWS

---

🤖 In AI Agent Systems:

- Agent decides → which tool to call
- Tool function executes → using Boto3
- Boto3 interacts → with AWS services

Example:

def check_availability():
    db = boto3.client('dynamodb')
    # query DB

👉 So:
LLM (decision) → Tool → Boto3 → AWS → Result → LLM

---

🔹 Best Practices:

- Use IAM roles instead of keys
- Handle exceptions (try/except)
- Use pagination for large data
- Keep clients outside handler in Lambda (reuse)

---

⚡ One-liner (Interview Ready):

Boto3 is the Python SDK for AWS that enables developers to programmatically
interact with AWS services, making it a core component in serverless
and agent-based architectures.
'''