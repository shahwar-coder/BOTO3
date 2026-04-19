'''
⚡ AWS Lambda — When to Use vs When NOT to Use

🔹 When to Use Lambda:

1. Event-driven workloads
   - Triggered by API Gateway, S3 uploads, queues, or agent tool calls
   - Example: User requests hotel booking → Lambda executes booking logic

2. Short-lived tasks (stateless)
   - Functions that run for a few seconds/minutes
   - Example: Validate input, fetch data, call APIs

3. Tool execution in AI agents
   - Acts as backend for function/tool calls
   - Example: get_weather(), check_availability()

4. Low-to-medium traffic systems
   - Pay-per-use → cost efficient when not constantly running

5. Rapid development / serverless architecture
   - No infra management → focus on logic

---

🔹 When NOT to Use Lambda:

1. Long-running processes
   - Max timeout (~15 minutes)
   - Example: video processing, heavy ML training ❌

2. High-performance / low-latency systems
   - Cold start delays can impact performance
   - Example: real-time trading systems ❌

3. Stateful applications
   - Lambda is stateless
   - Example: applications needing in-memory session persistence ❌

4. Heavy compute workloads
   - Limited CPU/GPU
   - Example: large-scale data processing pipelines ❌

5. Constant high traffic (always running)
   - May become expensive vs EC2/containers
   - Example: always-on backend services ❌

---

🔹 Rule of Thumb:

Use Lambda when:
👉 "Event-driven, short tasks, scalable, stateless"

Avoid Lambda when:
👉 "Long-running, stateful, high-performance, always-on systems"

---

⚡ One-liner:
AWS Lambda is ideal for event-driven, short-lived, stateless execution—but not for long-running, stateful, or high-performance workloads.
'''