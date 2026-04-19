'''
🧠 PROMPT ENGINEERING TECHNIQUES — SHORT NOTES + EXAMPLES

------------------------------------------------------------
1️⃣ ZERO-SHOT PROMPTING
------------------------------------------------------------
👉 No examples, just instruction

Use when:
- Task is simple
- Model already understands domain

Example:
Prompt:
"Translate this to French: I love AI"

Output:
"J’aime l’IA"

------------------------------------------------------------
2️⃣ FEW-SHOT PROMPTING
------------------------------------------------------------
👉 Provide examples to guide pattern

Use when:
- Format matters
- Model needs guidance

Example:
Prompt:
"Convert to uppercase:
cat → CAT
dog → DOG
bird →"

Output:
"BIRD"

------------------------------------------------------------
3️⃣ CHAIN-OF-THOUGHT (CoT)
------------------------------------------------------------
👉 Force step-by-step reasoning

Use when:
- Math, logic, multi-step problems

Example:
Prompt:
"Roger has 5 balls, buys 2 cans with 3 balls each. Think step by step."

Output:
"5 + (2×3) = 11"

------------------------------------------------------------
4️⃣ SELF-CONSISTENCY
------------------------------------------------------------
👉 Generate multiple reasoning paths → pick most common answer

Use when:
- Complex reasoning
- Reduce hallucination

Example:
Ask same math question multiple times internally
→ Majority answer = final

------------------------------------------------------------
5️⃣ TREE-OF-THOUGHT (ToT)
------------------------------------------------------------
👉 Explore multiple solution paths like a tree

Use when:
- Complex decision making
- Planning problems

Example:
Problem: Reach 24 using numbers [4, 5, 6]

Paths:
(4+5)*6 = 54 ❌
(6×4)+5 = 29 ❌
(6×4) = 24 ✅

Best path selected

------------------------------------------------------------
6️⃣ ReAct (Reason + Act)
------------------------------------------------------------
👉 Think → Call tool → Observe → Repeat

Use when:
- Real-world tasks
- Tool usage

Example:
Q: "Weather in Manali?"

Thought: Need weather data
Action: call_weather_api("Manali")
Observation: 5°C
Final Answer: "It’s 5°C in Manali"

------------------------------------------------------------
7️⃣ ROLE / SYSTEM PROMPTING
------------------------------------------------------------
👉 Assign role/persona

Use when:
- Control tone, expertise

Example:
"You are a senior backend engineer. Explain REST APIs."

------------------------------------------------------------
8️⃣ INSTRUCTION TUNING STYLE
------------------------------------------------------------
👉 Clear, structured instructions

Use when:
- Precise outputs needed

Example:
"Summarize in 3 bullet points. Keep under 50 words."

------------------------------------------------------------
9️⃣ OUTPUT FORMAT CONTROL
------------------------------------------------------------
👉 Force structured output (JSON, table)

Use when:
- API / production systems

Example:
"Return response in JSON:
{name, age}"

Output:
{"name": "John", "age": 25}

------------------------------------------------------------
🔟 RETRIEVAL-AUGMENTED PROMPTING (RAG)
------------------------------------------------------------
👉 Inject external knowledge into prompt

Use when:
- Need accurate, domain-specific info

Example:
Context:
"Company policy: 20 leave days"

Prompt:
"Based on above, how many leaves allowed?"

Output:
"20 days"

------------------------------------------------------------
⚡ ONE-LINER SUMMARY
------------------------------------------------------------
Prompt Engineering = controlling LLM behavior using structure,
examples, reasoning, tools, and context.
'''