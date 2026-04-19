'''
⚡ AWS Lambda — Short Notes

🔹 What it is:
AWS Lambda is a serverless compute service that runs your code on-demand
without managing servers.

👉 Think:
Lambda = “Run code when needed (event-driven), AWS handles infra”

---

🔹 Key Characteristics:

- 🧩 Serverless (no servers to manage)
- ⚡ Event-driven (runs on trigger)
- ⏱️ Pay per execution (not idle time)
- 📦 Supports multiple languages (Python, Node.js, etc.)
- 🔁 Auto-scales automatically

---

🔹 How it works (flow):

1. Event occurs
   - API call (API Gateway)
   - File upload (S3)
   - Agent tool call

2. Lambda function is triggered

3. Your code executes

4. Returns response

---

🔹 Example (in Agent system):

Tool: get_weather()

Agent decides:
{
  "tool": "get_weather",
  "arguments": {"city": "Manali"}
}

👉 Backend:
- Lambda function executes API call to weather service
- Returns result → agent continues

---

🔹 Where Lambda fits in AI Agents:

- Executes tools (function calling backend)
- Connects to DB / APIs
- Runs business logic
- Acts as bridge between LLM and real systems

---

🔹 Simple Python Lambda Example:

def lambda_handler(event, context):
    city = event.get("city")
    # call external API (mock)
    return {
        "temperature": "5°C",
        "city": city
    }

---

🔹 Common Integrations:

- API Gateway → HTTP endpoints
- S3 → file processing
- DynamoDB → database
- Bedrock Agents → tool execution

---

⚡ One-liner:
AWS Lambda = Serverless execution engine that runs your tool logic
when the agent (LLM) decides to take action.
'''