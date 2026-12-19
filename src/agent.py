from typing import List
from src.config import settings

class RecallIQAgent:
    """Customer-support agent with Hindsight memory and a safe local demo fallback."""

    def __init__(self):
        self.hindsight = None
        self.hindsight_available = False
        self.local_memories = {}
        try:
            from hindsight_client import Hindsight
            self.hindsight = Hindsight(base_url=settings.hindsight_url)
            # A harmless health probe. The first retain/recall call is the definitive check.
            import requests
            response = requests.get(settings.hindsight_url.rstrip("/") + "/health", timeout=2)
            self.hindsight_available = response.ok
        except Exception:
            self.hindsight = None
            self.hindsight_available = False

        self.llm = None
        if settings.groq_api_key:
            try:
                from openai import OpenAI
                self.llm = OpenAI(
                    api_key=settings.groq_api_key,
                    base_url="https://api.groq.com/openai/v1"
                )
            except Exception:
                self.llm = None

    def bank_id(self, customer_id: str) -> str:
        safe = "".join(c.lower() if c.isalnum() or c in "-_" else "-" for c in customer_id)
        return f"{settings.memory_prefix}-{safe[:48]}"

    def _local_add(self, customer_id: str, text: str):
        self.local_memories.setdefault(customer_id, []).append(text)

    def _retain(self, customer_id: str, text: str):
        self._local_add(customer_id, text)
        if self.hindsight:
            try:
                self.hindsight.retain(bank_id=self.bank_id(customer_id), content=text)
                self.hindsight_available = True
            except Exception:
                self.hindsight_available = False

    def _recall(self, customer_id: str, query: str) -> List[str]:
        results = []
        if self.hindsight:
            try:
                response = self.hindsight.recall(bank_id=self.bank_id(customer_id), query=query, budget="low")
                results = [r.text for r in getattr(response, "results", [])]
                self.hindsight_available = True
            except Exception:
                self.hindsight_available = False
        if not results:
            # Simple local fallback keeps the demo usable without a running Hindsight server.
            results = self.local_memories.get(customer_id, [])[-8:]
        return results

    def _generate(self, customer_id: str, query: str, memories: List[str]) -> str:
        context = "\n".join(f"- {m}" for m in memories) if memories else "- No prior customer history found."
        if self.llm:
            system = """You are RecallIQ, a careful customer-support copilot.
Use retrieved customer history when relevant. Never invent account facts, refund status, policies, or actions.
If context is missing, ask one focused question. Be empathetic and concise.
Do not request passwords, OTPs, card numbers or other secrets. Do not claim to have executed refunds or account changes.
Mention relevant prior issue/outcome naturally, without exposing internal memory machinery."""
            try:
                completion = self.llm.chat.completions.create(
                    model=settings.groq_model,
                    messages=[
                        {"role":"system","content":system},
                        {"role":"user","content":f"Customer ID: {customer_id}\nRetrieved memory:\n{context}\n\nCurrent issue:\n{query}\n\nWrite the next support response."}
                    ],
                    temperature=0.3,
                    max_tokens=450
                )
                return completion.choices[0].message.content or "I’m sorry you’re experiencing this. Could you share a little more detail?"
            except Exception as exc:
                return f"I’m sorry you’re experiencing this. I found {len(memories)} relevant memory item(s), but the language model request failed. Please check the Groq key/model and try again. ({type(exc).__name__})"
        if memories:
            return ("I’m sorry this is happening. I checked the customer history and found:\n\n"
                    + "\n".join(f"- {m}" for m in memories[-3:])
                    + "\n\nI’ll use that context rather than asking you to repeat everything. Could you confirm whether the issue is still occurring?")
        return ("I’m sorry you’re running into this. I don’t yet have previous support history for this customer. "
                "Could you share the order/reference number (never a password, OTP or full card number) and when the issue began?")

    def respond(self, customer_id: str, message: str):
        memories = self._recall(customer_id, message)
        answer = self._generate(customer_id, message, memories)
        self._retain(customer_id, f"Customer message: {message}\nSupport response: {answer}")
        mode = "Hindsight recall + retain" if self.hindsight_available else "Local demo memory"
        return {"answer": answer, "meta": f"{mode} · {len(memories)} relevant memory item(s) retrieved"}

    def record_outcome(self, customer_id: str, issue: str, outcome: str):
        self._retain(customer_id, f"Support outcome: Issue: {issue}. Outcome: {outcome}.")
        return "Outcome saved. Future responses can use this resolution."

    def brief(self, customer_id: str) -> str:
        memories = self._recall(customer_id, "Summarise the customer's history, unresolved issues, preferences and successful resolutions.")
        if self.hindsight:
            try:
                answer = self.hindsight.reflect(
                    bank_id=self.bank_id(customer_id),
                    query="Summarise this customer's history, unresolved issues, preferences and successful resolutions. Clearly distinguish known facts from unknowns.",
                    budget="low"
                )
                text = getattr(answer, "text", str(answer))
                if text:
                    return text
            except Exception:
                pass
        if not memories:
            return "No history is available for this customer yet."
        return "Customer history summary:\n\n" + "\n".join(f"• {m}" for m in memories[-8:])

    def get_memories(self, customer_id: str) -> List[str]:
        memories = self._recall(customer_id, "Customer support history, issues and resolutions")
        return memories

    def seed_demo(self, customer_id: str):
        samples = [
            "Customer prefers email updates and concise explanations.",
            "2026-12-10: Customer reported order ORD-8821 payment captured but order status remained pending.",
            "Support asked customer to wait for payment reconciliation; customer was frustrated by repeated generic replies.",
            "2026-12-11: Reconciliation completed; order status updated. Customer confirmed the issue was resolved.",
            "2026-12-14: Customer reported refund for returned item ORD-7710 had not appeared. Support verified return receipt and escalated refund trace; no final outcome recorded."
        ]
        for item in samples:
            self._retain(customer_id, item)
        return f"Loaded {len(samples)} synthetic memories for {customer_id}."
