# RecallIQ — AI Customer Support That Learns

**Tagline:** Every conversation remembered. Every solution smarter.

RecallIQ is a customer-support copilot that retrieves a customer's past issues, attempted fixes and outcomes before generating its next response. It uses **Hindsight** as its persistent memory layer and **Groq** for LLM inference.

> This is a hackathon prototype. Demo data is synthetic. Human approval is required before consequential account actions.

## Core workflow

`Customer message → Hindsight Recall → Context-aware response (Groq) → Hindsight Retain → Hindsight Reflect (briefing)`

- **Recall:** search customer-specific memory before every response.
- **Retain:** store the new conversation and support outcome.
- **Reflect:** generate a customer briefing from accumulated memory.
- **Isolation:** each customer ID maps to a separate Hindsight bank.

## Quick start

### 1. Requirements
- Python 3.10+
- Docker Desktop (for local Hindsight) or a Hindsight Cloud endpoint
- Groq API key: https://console.groq.com/keys
- BAND Desktop: https://www.band.ai (required by the event brief)

### 2. Configure
```bash
git clone <your-public-repository-url>
cd RecallIQ
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```
Add your `GROQ_API_KEY` to `.env`. Do not commit `.env`.

### 3. Start Hindsight
Docker Compose reads `.env`:
```bash
docker compose up -d
```
Hindsight API: http://localhost:8888  
Hindsight UI: http://localhost:9999

If using Hindsight Cloud, set `HINDSIGHT_API_URL` to your instance URL and follow the provider's current authentication instructions.

### 4. Run RecallIQ
```bash
streamlit run app.py
```
Open the local URL shown by Streamlit (usually http://localhost:8501).

### 5. Run the demo
1. Keep customer ID `CUST-1042`.
2. Click **Load sample customer history**.
3. Ask: `My refund for the returned item is still pending.`
4. Observe that the agent recalls the earlier refund trace and does not treat the customer as new.
5. Click **Generate customer briefing**.
6. Mark the issue resolved and ask a related question again to show the memory loop.

For the strongest proof, open the Hindsight UI in another browser tab and show the customer bank's stored memories.

## Demo story (60–90 seconds)

“Imagine a customer contacting support for the third time. A normal chatbot starts from zero and makes them repeat the story. RecallIQ retrieves the earlier payment and refund incidents, remembers what was already tried, and responds with the next useful step. When the issue is resolved, that outcome is retained. The next conversation starts smarter.”

## Architecture
- `app.py`: Streamlit user interface and demo flow.
- `src/agent.py`: memory orchestration, response generation and safe fallback.
- `src/config.py`: environment configuration.
- Hindsight: persistent memory service.
- Groq: OpenAI-compatible chat completions endpoint.

## BAND Desktop requirement
The event problem statement requires participants to download and use BAND AI Desktop. Install it from https://www.band.ai and use it as part of your build workflow. For credible evidence:
1. Create a BAND room for this repository.
2. Assign separate review tasks (for example, implementation review, test review and demo/readme review) to available coding agents.
3. Ask agents to inspect the project, report findings and review fixes.
4. Keep the actual room transcript/screenshots and describe exactly what was done in your submission.

Do not claim BAND runtime orchestration unless you actually implement and demonstrate it. The current product architecture uses Hindsight for customer memory; BAND Desktop is included as the required development workflow.

## Configuration and fallback behaviour
- If Hindsight is unreachable, the app uses an in-process local memory fallback so the UI remains demoable. The sidebar labels this mode. **A fallback demo is not proof of Hindsight integration.**
- If `GROQ_API_KEY` is absent, a deterministic demo response is used. Configure Groq for the full AI experience.
- The app stores synthetic demo memories in Hindsight under customer-specific bank IDs.

## Limitations / production hardening
Before real customer deployment, add authentication, role-based access, retention/deletion controls, encryption, audit logging, rate limits, observability, evaluation tests, PII redaction and a human approval workflow for refunds or account changes. Validate the Hindsight bank lifecycle and API authentication for your chosen deployment.

## Submission checklist
- [ ] Public GitHub repository with clean code and README.
- [ ] Confirm Hindsight is connected; show retain, recall and reflect in the demo.
- [ ] BAND Desktop usage evidence (room transcript/screenshots and a truthful explanation).
- [ ] Demo video showing a new conversation and a returning customer.
- [ ] Live demo tested on the presentation machine.
- [ ] Article, social post and video deliverables completed by every team member according to the event's content guide.
- [ ] Explain exactly how Hindsight memory is used.
- [ ] Add screenshots and final public URLs to the submission form.

## Official resources
- Hindsight docs: https://hindsight.vectorize.io/
- Hindsight GitHub: https://github.com/vectorize-io/hindsight
- Hindsight Cloud: https://ui.hindsight.vectorize.io
- BAND: https://www.band.ai
- Groq: https://groq.com/
