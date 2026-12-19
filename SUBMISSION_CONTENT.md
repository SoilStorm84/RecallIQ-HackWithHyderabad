# RecallIQ — Submission Content Pack

Replace bracketed fields with your actual details. Do not publish claims or screenshots until you have run the app and verified the integrations.

## Project description
RecallIQ is a memory-powered customer support copilot. It uses Hindsight to retrieve a customer's previous issues, attempted troubleshooting steps, preferences and outcomes before responding. New conversations and resolutions are retained so that future interactions can be more relevant. Groq provides language-model inference, while Streamlit provides the support workspace.

## How Hindsight is used
RecallIQ uses all three core Hindsight operations:
- **Recall:** retrieves relevant memories from the bank associated with the current customer ID before generating a reply.
- **Retain:** stores the latest customer message, agent response and explicit support outcomes.
- **Reflect:** creates a customer briefing from accumulated memories, including unresolved issues and successful resolutions.

The memory bank ID is derived from the customer ID, keeping demo customers logically separated. The memory timeline in the UI makes retrieved context visible.

## Article draft
### RecallIQ: Customer Support That Remembers

Customer support often fails in a frustratingly simple way: customers have to explain the same problem every time they contact a company. The previous ticket may contain the order reference, troubleshooting steps and escalation history, but that context is rarely available at the moment it is needed.

RecallIQ explores a different approach. It is an AI customer-support copilot built around persistent memory. Before drafting a response, it retrieves relevant customer history from Hindsight. It then uses that context to prepare a more informed reply. After the interaction, it stores the new conversation and any confirmed resolution so the next interaction can build on it.

Hindsight is central to the design, not an add-on chat log. Recall retrieves relevant facts, retain stores new experiences, and reflect generates a higher-level briefing from the customer's accumulated history. This creates a visible learning loop across conversations.

For the prototype, we use synthetic customer cases to demonstrate recurring payment and refund issues. A returning customer can be recognised by a customer ID, and the agent can refer to what support has already tried rather than restarting from zero. Groq powers response generation, and Streamlit provides a simple support workspace.

RecallIQ is a prototype, not an autonomous refund system. It does not claim to execute account actions, and consequential decisions require human review. Before production use, it would need authentication, privacy controls, auditability, data-retention policies and robust evaluation.

The broader idea is straightforward: customer support should not merely answer the latest message. It should learn from the service history and make the next interaction better.

## Social media post
🚀 Introducing RecallIQ — Every conversation remembered. Every solution smarter.

Most support bots forget the customer as soon as a chat ends. RecallIQ uses Hindsight persistent memory to recall previous issues, attempted fixes and outcomes before responding.

Built with:
🧠 Hindsight — retain, recall & reflect  
⚡ Groq — LLM inference  
🐍 Python — agent logic  
🖥️ Streamlit — support workspace

The goal: stop making customers repeat themselves and make every interaction build on the last.

#HackWithHyderabad #AI #AIAgents #Hindsight #CustomerExperience #BuildInPublic

## 90-second demo video script
**0:00–0:10 — Problem**  
“Customers hate repeating the same issue. Traditional chatbots often start every conversation from zero.”

**0:10–0:25 — Introduce RecallIQ**  
“This is RecallIQ, a customer support agent built with Hindsight memory. Each customer has a dedicated memory bank.”

**0:25–0:45 — Seed and query**  
“Here is our synthetic customer CUST-1042. I load the sample history, including a previous payment issue and a pending refund trace. Now I ask: ‘My refund for the returned item is still pending.’”

**0:45–1:05 — Show memory**  
“Before responding, RecallIQ retrieves relevant history. It can see what was reported and what support already tried. The response can continue from that context instead of asking the customer to start again.”

**1:05–1:20 — Show learning**  
“We can record the outcome and generate a customer briefing. Hindsight retain stores new experiences, recall retrieves them later, and reflect builds a higher-level summary.”

**1:20–1:30 — Close**  
“RecallIQ: every conversation remembered, every solution smarter.”

## Team member content checklist
Every team member must complete the article, social media post and video deliverables required by the event. Adapt the drafts above and follow the official content guide's format and posting requirements.
