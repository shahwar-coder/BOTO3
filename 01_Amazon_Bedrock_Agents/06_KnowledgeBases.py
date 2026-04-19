'''
🧠 Amazon Bedrock Knowledge Base — Short Note

🔹 What it is:
A Knowledge Base in Amazon Bedrock is a managed RAG (Retrieval-Augmented Generation)
feature that lets your AI agent retrieve accurate information from your own data
(docs, PDFs, websites) instead of relying only on the LLM’s training.

👉 Think:
Knowledge Base = “External memory + search layer for your agent”

---

🔹 How it works (simple flow):

1. Ingest Data
   - Upload documents (S3, SharePoint, etc.)
   - Bedrock splits them into chunks

2. Embed & Store
   - Converts text → embeddings (vectors)
   - Stores in a vector database (e.g., OpenSearch, Pinecone)

3. Retrieve (at runtime)
   - User asks question
   - System finds most relevant chunks

4. Inject into Prompt
   - Retrieved context is added to LLM prompt

5. Generate Answer
   - LLM answers using grounded, factual data

---

🔹 Example:

User: "What is our leave policy?"

Agent:
→ Calls Knowledge Base
→ Retrieves: "Employees get 20 vacation days"
→ Responds: "You have 20 vacation days per year"

---

🔹 Why it matters:

- ✅ Reduces hallucination
- ✅ Uses real company data
- ✅ Keeps answers up-to-date
- ✅ No need to fine-tune models

---

🔹 Key Components:

- Data source (S3 / docs)
- Embedding model
- Vector DB
- Retrieval + prompt injection

---

⚡ One-liner:
Bedrock Knowledge Base = Managed RAG system that lets agents
retrieve and use real-world data for accurate responses.
'''