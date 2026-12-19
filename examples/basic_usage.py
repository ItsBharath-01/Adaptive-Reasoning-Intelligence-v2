"""Minimal Python example for ARI v2."""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "untoldideas/Adaptive-Reasoning-Intelligence-v2"

tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    torch_dtype="auto",
    device_map="auto",
)
model.eval()

messages = [
    {"role": "user", "content": "Give me three practical ways to reduce overfitting."}
]
input_ids = tokenizer.apply_chat_template(
    messages,
    add_generation_prompt=True,
    tokenize=True,
    return_tensors="pt",
).to(model.device)

with torch.inference_mode():
    output_ids = model.generate(
        input_ids,
        max_new_tokens=256,
        do_sample=False,
    )

new_tokens = output_ids[0, input_ids.shape[-1]:]
print(tokenizer.decode(new_tokens, skip_special_tokens=True))
