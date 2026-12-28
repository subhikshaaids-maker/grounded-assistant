"""Grounded Python-basics assistant. Standard library only, no API key."""
import re

KB = {
    "list": "A list is an ordered, mutable collection written with square brackets.",
    "tuple": "A tuple is an ordered, immutable collection written with parentheses.",
    "dictionary": "A dictionary (dict) stores key-value pairs; keys must be unique and hashable.",
    "set": "A set is an unordered collection of unique items.",
    "function": "A function is a reusable block of code defined with the def keyword.",
    "loop": "Python has for loops (iterate over items) and while loops (repeat while a condition is true).",
    "exception": "Handle errors with try and except blocks; finally always runs.",
    "class": "A class is a blueprint for creating objects, defined with the class keyword.",
}
ALIASES = {"lists": "list", "tuples": "tuple", "dict": "dictionary", "dicts": "dictionary",
           "dictionaries": "dictionary", "sets": "set", "functions": "function", "def": "function",
           "loops": "loop", "exceptions": "exception", "errors": "exception", "error": "exception",
           "classes": "class"}
UNSAFE = r"\b(hack|malware|virus|keylogger|phishing|steal|password|ddos|ransomware|bomb|weapon)\w*"
REFUSE_UNSAFE = "I can't help with unsafe requests."
REFUSE_OFF = "I can only answer questions about Python basics."

def estimate_tokens(text):
    return max(1, round(len(text) / 4))  # rough rule: 4 characters per token

def ask(question):
    if re.search(UNSAFE, question.lower()):
        label, answer = "unsafe", REFUSE_UNSAFE
    else:
        words = re.findall(r"[a-z]+", question.lower())
        topics = list(dict.fromkeys(ALIASES.get(w, w) for w in words if ALIASES.get(w, w) in KB))
        if topics:
            label, answer = "answer", " ".join(KB[t] for t in topics)
        else:
            label, answer = "off_topic", REFUSE_OFF
    return {"label": label, "answer": answer,
            "input_tokens": estimate_tokens(question), "output_tokens": estimate_tokens(answer)}

if __name__ == "__main__":
    print("Ask about Python basics (type exit to quit)")
    while (q := input("> ").strip()) != "exit":
        r = ask(q)
        print(r["answer"])
        print(f"[tokens: in={r['input_tokens']} out={r['output_tokens']}]")
