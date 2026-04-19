'''
🧠 AWS Lambda Execution Models — Detailed Short Notes

There are 3 main ways Lambda gets triggered:
1. Push-Based
2. Event-Based
3. Poll-Based

The key difference = WHO initiates execution + HOW data flows

------------------------------------------------------------
🔵 1. PUSH-BASED MODEL (Request → Response)
------------------------------------------------------------

🔹 Core Idea:
Lambda is invoked directly by a request, and a response is expected immediately.

🔹 Who triggers it?
👉 External caller (User / Client / API Gateway)

🔹 Flow:
Client → API Gateway → Lambda → DB/API → Response → Client

🔹 Characteristics:
- Synchronous (blocking)
- Immediate response required
- Used for real-time interactions

🔹 Example:

User calls:
GET /get-room-availability

Lambda:
- Queries DB
- Returns available rooms

Response:
{
  "rooms": ["Deluxe", "Standard"]
}

🔹 Use Cases:
- REST APIs
- Chatbots
- Booking systems

🔹 Key Insight:
👉 Lambda behaves like a backend server

🔹 One-liner:
Push = “Request comes in → Lambda processes → returns response”

------------------------------------------------------------
🟢 2. EVENT-BASED MODEL (Trigger → Async Processing)
------------------------------------------------------------

🔹 Core Idea:
Lambda is triggered automatically when an event occurs.
No direct response is expected.

🔹 Who triggers it?
👉 AWS services (S3, SNS, EventBridge, etc.)

🔹 Flow:
Event (S3 upload / SNS message) → Lambda → Process → Done

🔹 Characteristics:
- Asynchronous
- No user waiting for response
- Fire-and-forget model

🔹 Example:

User uploads image to S3

S3 triggers Lambda:
- Resize image
- Save processed version

👉 No API call, no direct response

🔹 Use Cases:
- File processing
- Notifications
- Background automation

🔹 Key Insight:
👉 Lambda reacts to events automatically

🔹 One-liner:
Event = “Something happens → Lambda reacts”

------------------------------------------------------------
🟣 3. POLL-BASED MODEL (Stream → Lambda pulls data)
------------------------------------------------------------

🔹 Core Idea:
Lambda continuously polls (pulls) data from streams or queues and processes it in batches.

🔹 Who triggers it?
👉 Lambda service itself (polling mechanism)

🔹 Data Sources:
- DynamoDB Streams
- Kinesis
- SQS (event source mapping)

🔹 Flow:
Stream/Queue → Lambda polls → Batch processing → Output

🔹 Characteristics:
- Asynchronous
- Batch processing
- High-throughput systems

🔹 Example:

User activity logs → Kinesis stream

Lambda:
- Polls stream
- Processes logs
- Updates analytics DB

🔹 Use Cases:
- Real-time analytics
- Log processing
- Data pipelines

🔹 Key Insight:
👉 Lambda pulls data instead of being pushed

🔹 One-liner:
Poll = “Lambda keeps checking and processing new data”

------------------------------------------------------------
🔥 FINAL COMPARISON (INTERVIEW READY)
------------------------------------------------------------

Push:
- Trigger: User/API
- Type: Sync
- Example: REST API
- Response: Immediate

Event:
- Trigger: AWS event
- Type: Async
- Example: S3 upload
- Response: Not required

Poll:
- Trigger: Lambda polling
- Type: Async + batch
- Example: Kinesis stream
- Response: Not user-facing

------------------------------------------------------------
⚡ FINAL INSIGHT
------------------------------------------------------------

👉 Same Lambda, different execution styles:

- Push → real-time request handling
- Event → automation on triggers
- Poll → continuous data processing

------------------------------------------------------------
⚡ ONE-LINER
------------------------------------------------------------

Lambda execution models differ by trigger type:
Push (request-driven), Event (trigger-driven), Poll (data-stream driven).
'''