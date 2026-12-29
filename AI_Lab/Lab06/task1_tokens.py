import re
inputs = ["Hello, world! Ready?", "I can't submit late.", "mail help@campus.example.edu",
          "Course CS4944 lab-6", "", "میرا پاس ورڈ بھول گیا"]
try:
    from transformers import AutoTokenizer
    model_tok = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")
except Exception:
    model_tok = None
    print("Model tokenizer not available on this machine.")

for i, text in enumerate(inputs):
    ws, wl = text.split(), re.findall(r"\b\w+\b", text)
    print(f"\nOriginal: {text!r}")
    print(f"  whitespace ({len(ws)}): {ws}")
    print(f"  word-like  ({len(wl)}): {wl}")
    if model_tok and i < 2:
        t = model_tok.tokenize(text)
        print(f"  subword    ({len(t)}): {t}")
