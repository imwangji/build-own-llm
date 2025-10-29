import re
from simple_tokenizer import SimpleTokenizerV1

with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()
    preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
    preprocessed = [item.strip() for item in preprocessed if item.strip()]
    vocab = sorted(set(preprocessed))
    vocab = {s: i for i, s in enumerate(vocab)}

tokenizer = SimpleTokenizerV1(vocab)
text = "I HAD always thought Jack Gisburn rather a cheap genius"
ids = tokenizer.encode(text)
print("Token IDs:", ids)
decoded_text = tokenizer.decode(ids)
print("Decoded Text:", decoded_text)