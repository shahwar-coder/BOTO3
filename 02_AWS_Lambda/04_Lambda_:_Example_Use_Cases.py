'''
⚡ AWS Lambda — Short Notes (2 Key Use Cases)

------------------------------------------------------------
🖼️ 1. Image Processing (S3 + Lambda)
------------------------------------------------------------

🔹 What it is:
An event-driven system where uploading a file to S3 automatically triggers Lambda to process it.

🔹 Flow:
User uploads image → S3 → triggers Lambda → Lambda processes → stores output in S3

🔹 What Lambda does:
- Resize images
- Compress files
- Generate thumbnails

🔹 Key Idea:
👉 No manual trigger — S3 event automatically invokes Lambda

🔹 Why use Lambda:
- Fully serverless
- Auto-scales with uploads
- Perfect for background processing

🔹 Example:
Upload profile picture → Lambda creates mobile/web versions

---

------------------------------------------------------------
🌐 2. REST API (API Gateway + Lambda + S3)
------------------------------------------------------------

🔹 What it is:
A request-response backend system where API Gateway routes HTTP requests to Lambda.

🔹 Flow:
Client → API Gateway → Lambda → S3/DB → Lambda → API Gateway → Client

🔹 What Lambda does:
- Executes business logic
- Fetches data from S3 / DB
- Returns response

🔹 Key Idea:
👉 Lambda acts as backend server (without managing servers)

🔹 Why use Lambda:
- Easy API creation
- Pay per request
- No infrastructure management

🔹 Example:
GET /products → Lambda reads JSON from S3 → returns data

---

------------------------------------------------------------
⚡ Final Insight
------------------------------------------------------------

👉 Same Lambda, two patterns:

- Event-driven (S3 trigger) → background processing
- Request-driven (API Gateway) → backend APIs

---

⚡ One-liner:
AWS Lambda supports both event-based automation and API-based backends,
making it a core building block in serverless architectures.
'''