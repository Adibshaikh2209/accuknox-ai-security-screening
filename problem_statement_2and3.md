# Problem Statement 2

### 1. Where would you rate yourself on (LLM, Deep Learning, AI, ML)?
*[A = can code independently; B = can code under supervision; C = have little or no understanding]*

**Solution:**
- **A** = can code independently
- **B** = can code under supervision *(preferred)*

---

### 2. What are the key architectural components to create a chatbot based on LLM? Please explain the approach on a high-level.

**Solution:**

Whilst developing your own LLM-powered chatbot you quickly recognise that whilst the LLM is a key component, there are several other key components which are combined to create a robust system:

- **Frontend and API** – Users send prompts to, and receive responses from, this part of the system. Underneath I always include a basic back-end (such as a Flask API) to perform checks on inputs (including restricting request rates and checking for PII) before anything is passed to the LLM.
- **Orchestration** – Instead of sending a user’s raw input directly to the LLM, an orchestrator combines together information such as system prompts, previous chat messages, and formatting guidance to create a well-structured prompt.
- **Retrieval (and memory – RAG)** – As LLMs do not have access to confidential and/or current information, these are combined with external information sources (known as a knowledge-base). Information is then divided up into sections which are converted into vector representations (embeddings) and saved in a database (such as ChromaDB). When a user makes a query, the most relevant sections of information are retrieved to support generation of responses (and reduce the risk of ‘hallucinated’ information being returned). Again, a dedicated memory component is used to record user inputs (from a few previous exchanges).
- **LLM** – Either via a cloud service or by running locally, this is where the LLM performs the thinking to produce a response based on the information prepared by the orchestrator.
- **Guardrails** – Again, as this is for production use, input and output validation cannot be avoided. Prior to sending prompts to the LLM, guardrails are used to detect (for example) prompt injection attempts and any PII. Outputs are then validated to ensure they are both relevant and conform to pre-defined structures – and that nothing inappropriate is returned.
- **Analysis** – Finally, you analyse system performance (response times, number of tokens processed, etc.) along with information relating to successful and unsuccessful requests. This allows you to analyse responses to identify areas for improvement.

Broadly speaking, the process works as follows: users make API requests which are analysed using the guardrails. The orchestrator then collects appropriate information (both from a vector database and from previous user exchanges) which is passed to the LLM for processing. Output validation then occurs and finally responses are returned to users.

Typically I first construct a basic version of such a system to establish that both information retrieval and response times are performing adequately. Additional enhanced guardrails and analysis facilities are then added.

---

### 3. Please explain vector databases. If you were to select a vector database for a hypothetical problem (you may define the problem) which one will you choose, and why?

**Solution:**

Vector database is used to store the embeddings in dense numeric vector based on semantic meaning on the basis of weight of the sentence which was broken down to tokens and can be used in RAG which help to catch same meaning based on user inputs. There are several types of database which is ChromaDB, Pinecone, FAISS, Qdrant, etc.

In one of my recent RAG project I used ChromaDB as vector database with the simple object to build a RAG based Q&A chatbot and system prompt is given in such a way that it can answer the question without going reading the whole pdf which can be run locally as well on cloud if required.

# Problem Statement 3
https://github.com/Adibshaikh2209/diabetic-retinopathy-ordinal-xai
The best project that i am proud to share is "Agreement-Aware Ordinal Learning for Diabetic Retinopathy Grading", this work has been accepted at Computer Vison and Robotics 2026. This work is based on Kaggle's Competition APTOS 2019 Diabetic Retinopathy dataset where people commonly address this as any classification, but approach is different as this is a progressive disease consisting of 5 stages.
Starting form 0 to 4 with imbalance dataset in progressive order. My approach was to identify it in sequential manner which is called as "ordinal regression" using SWIN transformer model by achieving 82% accuracy and 0.9134 qwk.
