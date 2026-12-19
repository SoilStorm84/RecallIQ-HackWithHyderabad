# RecallIQ at a glance

**Problem:** Customers repeat the same support history across interactions.

**Solution:** A support agent that retrieves customer-specific memory before answering and stores new interactions/outcomes afterward.

**Memory engine:** Hindsight — Recall, Retain, Reflect.

**LLM:** Groq (configurable model).

**Interface:** Streamlit.

**Demo customer:** CUST-1042 (synthetic).

**Core proof:** Load sample history → ask about pending refund → inspect retrieved memories → generate briefing → retain resolution → return with a follow-up.

**Important:** Configure and verify live Hindsight and Groq before claiming full integration in the final submission.
