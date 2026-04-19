'''
⚡ AWS Lambda — Importance in Agent Systems (DB + APIs + LLM + Tool Calls)

🔹 What Lambda does:
AWS Lambda acts as the execution layer that connects your AI agent (LLM)
to real-world systems like databases, APIs, and external services.

👉 It runs the actual logic when a tool is called.

---

🔹 Why it is important:

- 🗄️ DB Access → Reads/writes data (user info, bookings)
- 🌐 API Calls → Calls external services (weather, payments)
- 🤖 LLM Integration → Can call LLM APIs (Bedrock/OpenAI) if needed
- 🛠 Tool Execution → Acts as backend for agent tools

👉 Lambda = bridge between “AI thinking” and “real-world execution”

---

🔄 Example: Hotel Booking Agent (End-to-End)

User:
"Plan and book a hotel in Manali for Dec 15–20"

1️⃣ Agent (LLM) plans:
- Check availability
- Check weather
- Book hotel

---

2️⃣ Tool Call: check_availability

Agent outputs:
{
  "tool": "check_availability",
  "arguments": {"location": "Manali", "dates": "Dec 15-20"}
}

👉 Lambda executes:
- Queries DB (DynamoDB/RDS)
- Returns available rooms

---

3️⃣ Tool Call: get_weather

👉 Lambda:
- Calls external Weather API
- Returns conditions

---

4️⃣ Tool Call: book_room

👉 Lambda:
- Writes booking to DB
- Calls payment API (if needed)

---

5️⃣ (Optional) LLM Call inside Lambda

👉 Lambda may:
- Call LLM for formatting / summarization
- Or enrich response

---

6️⃣ Final Flow:

Agent → Tool Call → Lambda → (DB / API / LLM) → Result → Agent → Response

---

🔹 Key Insight:

- LLM decides WHAT to do
- Lambda executes HOW it is done

---

⚡ One-liner:
AWS Lambda is critical in agent systems because it executes tool logic,
connecting LLM decisions to databases, APIs, and real-world actions.
'''