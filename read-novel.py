import re
import tiktoken
with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()
    preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
    preprocessed = [item.strip() for item in preprocessed if item.strip()]
    all_tokens = sorted(set(preprocessed))
    all_tokens.extend(["<|unk|>",""])
    vocab = {token: index for index, token in enumerate(all_tokens)}

tokenizer = tiktoken.encoding_for_model("gpt-3.5-turbo")
text = "I HAD always thought Jack Gisburn rather a cheap genius ddss"
ids = tokenizer.encode(text)
print("Token IDs:", ids)
decoded_text = tokenizer.decode(ids)
print("Decoded Text:", decoded_text)