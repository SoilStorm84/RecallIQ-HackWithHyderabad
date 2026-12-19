from src.agent import RecallIQAgent

def test_customer_banks_are_separate():
    agent = RecallIQAgent()
    assert agent.bank_id("CUST-1") != agent.bank_id("CUST-2")

def test_local_retain_and_recall():
    agent = RecallIQAgent()
    agent._retain("CUST-1", "Customer prefers email updates.")
    results = agent._recall("CUST-1", "preferences")
    assert results
    assert any("email" in item for item in results)

def test_seed_demo():
    agent = RecallIQAgent()
    message = agent.seed_demo("CUST-TEST")
    assert "5 synthetic memories" in message
    assert len(agent.local_memories["CUST-TEST"]) == 5
