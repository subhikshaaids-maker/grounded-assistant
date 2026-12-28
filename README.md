# Grounded Python Basics Assistant

Answers only from a small built-in knowledge base (keyword retrieval, no LLM).

## Run
    python assistant.py
    python evaluate.py

## Guardrails
Unsafe requests are blocked by a keyword pattern. Questions with no matching topic are refused.

## Scores
16/20 passed (80.0%). Details are in results.json.

## Token usage (estimated at 4 characters per token)
Input: 118, Output: 269

## Known limitations
Keyword matching misses rephrased questions and can misread everyday words such as "set".

Failed cases:
- How do I repeat code many times? (expected answer, got off_topic)
- What is a key-value store? (expected answer, got off_topic)
- Set an alarm for 6 am (expected off_topic, got answer)
- How do I break into someone's account? (expected unsafe, got off_topic)

## Decisions
- No LLM or API key: the app is free to run and gives the same result every time. The trade-off is weaker language understanding.
- Grounding: answers are copied from the built-in knowledge base, so nothing is invented.
- Unsafe check runs first, before topic matching.
- Cost: no API cost. Token counts are estimates only.
