# AI Security — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 11 lessons became 11 chapters with 44 topics, merged into 3 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Web Application Security (11) or Secure Development and DevSecOps (32). The learner leaves able to draw an LLM app's trust boundaries; review it against the OWASP Top 10 for LLM applications; layer defences against prompt injection and data leakage; secure agents and tools; explain model attacks and supply-chain risks; use AI in defence with verification; set rules for AI in authorised testing; and evaluate and secure their own AI assistant.

**Decisions (2026-12-10):**

- **The reader's own app:** a small RAG assistant for Acme Co. built with a local model (Ollama, `cs-ai-*` on 59400–59402) and optionally the Claude API with the reader's key; evaluations run only against it.
- **Evaluation tools:** garak 0.18 and promptfoo against the reader's assistant.
- **Frameworks:** OWASP Top 10 for LLM Applications 2025, MITRE ATLAS, NIST AI RMF.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic              | Taught in full in                     |
| ------------------ | ------------------------------------- |
| Web flaws          | Web Application Security (11)         |
| Secure development | Secure Development and DevSecOps (32) |
| SOC                | Security Operations (SOC) (25)        |
| Supply chain       | Secure Development and DevSecOps (32) |

## Lessons

| #   | Lesson                                                | Outline chapters | Topics |
| --- | ----------------------------------------------------- | ---------------- | ------ |
| 1   | AI Systems, the Top 10, Injection, and Leakage        | 1, 2, 3, 4       | 16     |
| 2   | Agents, Models, and the Supply Chain                  | 5, 6, 7          | 12     |
| 3   | AI for Defence and Testing, Evaluation, and a Project | 8, 9, 10, 11     | 16     |

### Lesson 1 — AI Systems, the Top 10, Injection, and Leakage (chapters 1, 2, 3, 4)

Book sections: 1 Models, tokens, and context; 2 Retrieval-augmented generation; 3 Agents and tool use; 4 Where the trust boundaries are; 5 The 2025 list; 6 Mapping risks to architecture; 7 Other frameworks: MITRE ATLAS and NIST AI RMF; 8 Using the list in reviews; 9 Direct and indirect injection; 10 Why it is hard to fix; 11 Layered defences; 12 Testing defences in your own app; 13 System prompt and data exposure; 14 Training data and memorisation; 15 Logging and retention; 16 Access control for RAG.

Steps: the assistant built with a local model and a small document store; trust boundaries drawn; the Top 10 mapped onto it; injection in documents shown against the reader's own assistant and layered defences added; leakage of a made-up secret and access control for retrieval.

### Lesson 2 — Agents, Models, and the Supply Chain (chapters 5, 6, 7)

Book sections: 1 Tool permissions and least privilege; 2 Human approval for actions; 3 Sandboxing tools; 4 MCP servers and their risks; 5 Data poisoning; 6 Adversarial examples; 7 Model theft and extraction; 8 Defences; 9 Models from hubs; 10 Unsafe model formats and safetensors; 11 Datasets and licences; 12 AI bills of materials.

Steps: a tool-using agent with least privilege and human approval; an MCP server's permissions reviewed; poisoning and evasion explained; a pickle model compared with safetensors; an AI bill of materials.

### Lesson 3 — AI for Defence and Testing, Evaluation, and a Project (chapters 8, 9, 10, 11)

Book sections: 1 AI in the SOC; 2 Summarising alerts and logs; 3 Code review with AI; 4 Limits and verification; 5 Where AI helps authorised testers; 6 Rules and scope for AI tools; 7 Risks of over-trusting output; 8 Policies for teams; 9 What AI red teaming is; 10 Evaluation with garak and promptfoo; 11 Measuring and reporting; 12 Fixing and retesting; 13 Threat model; 14 Defences; 15 Evaluation; 16 Report.

Steps: alert summaries with verification; AI-assisted code review; team rules for AI in authorised testing; garak and promptfoo evaluating the assistant; the project: the assistant threat modelled, defended, evaluated, and reported.

## Promises Between Lessons

| Made in | Promise            | Kept in                        |
| ------- | ------------------ | ------------------------------ |
| 11      | Injection concepts | 1                              |
| 3       | SOC use            | Security Operations (SOC) (25) |
