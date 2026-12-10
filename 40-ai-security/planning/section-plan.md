# AI Security — Lesson Plan

How the 11 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 11 chapters with 54 topics, merged into 4 lessons.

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
| 1   | AI Systems and the Top 10                             | 1, 2             | 11     |
| 2   | Prompt Injection and Data Leakage                     | 3, 4             | 12     |
| 3   | Agents, Models, and the Supply Chain                  | 5, 6, 7          | 14     |
| 4   | AI for Defence and Testing, Evaluation, and a Project | 8, 9, 10, 11     | 17     |

### Lesson 1 — AI Systems and the Top 10 (chapters 1, 2)

Book sections: 1 Models, tokens, and context windows; 2 System prompts and user input; 3 Retrieval-augmented generation; 4 Agents and tool use; 5 Local and hosted models; 6 Where the trust boundaries are; 7 The 2025 list; 8 Mapping risks to an architecture; 9 MITRE ATLAS; 10 NIST AI RMF; 11 Using the list in reviews.

Steps: the reader's assistant built with a local model in Ollama and a small document store; tokens, context, and system prompts; RAG; agents; local and hosted models; trust boundaries drawn; the Top 10, ATLAS, and AI RMF mapped onto it.

### Lesson 2 — Prompt Injection and Data Leakage (chapters 3, 4)

Book sections: 1 Direct injection; 2 Indirect injection through documents and web pages; 3 Why it is hard to fix; 4 Input and output filtering; 5 Privilege separation and layered defences; 6 Testing defences in your own app; 7 System prompt exposure; 8 Training data and memorisation; 9 Leaks through retrieval; 10 Access control for RAG; 11 Logging and retention; 12 Personal data and AI.

Steps: direct and indirect injection shown against the reader's own assistant; why it resists fixes; filtering, privilege separation, and layered defences added and tested; a made-up secret leaking through the system prompt and retrieval; access control for RAG; logging and personal data.

### Lesson 3 — Agents, Models, and the Supply Chain (chapters 5, 6, 7)

Book sections: 1 Tool permissions and least privilege; 2 Human approval for actions; 3 Sandboxing tools; 4 MCP servers and their risks; 5 Output handling before execution; 6 Data poisoning; 7 Backdoors; 8 Adversarial examples; 9 Model theft and extraction; 10 Defences; 11 Models from hubs; 12 Unsafe model formats and safetensors; 13 Datasets and licences; 14 AI bills of materials.

Steps: a tool-using agent with least privilege, human approval, a sandbox, and output checks; an MCP server's permissions reviewed; poisoning, backdoors, evasion, and extraction explained; a pickle model compared with safetensors; datasets and licences; an AI bill of materials.

### Lesson 4 — AI for Defence and Testing, Evaluation, and a Project (chapters 8, 9, 10, 11)

Book sections: 1 AI in the SOC; 2 Summarising alerts and logs; 3 AI-assisted code review; 4 Limits, hallucinations, and verification; 5 Where AI helps authorised testers; 6 Rules and scope for AI tools; 7 Risks of over-trusting output; 8 Policies for teams; 9 What AI red teaming is; 10 Evaluation with garak; 11 Evaluation with promptfoo; 12 Measuring and reporting; 13 Fixing and retesting; 14 Threat model; 15 Defences; 16 Evaluation; 17 Report.

Steps: alert summaries and code review with verification; team rules for AI in authorised testing; garak and promptfoo evaluating the assistant; findings fixed and retested; the project: the assistant threat modelled, defended, evaluated, and reported.

## Promises Between Lessons

| Made in | Promise            | Kept in                        |
| ------- | ------------------ | ------------------------------ |
| 11      | Injection concepts | 2                              |
| 4       | SOC use            | Security Operations (SOC) (25) |
