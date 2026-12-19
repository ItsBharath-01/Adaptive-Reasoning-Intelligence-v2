"""Run a local text-generation prompt with the published ARI v2 checkpoint.

Example:
    python inference.py --prompt "Explain why the sky appears blue."

The model is approximately 4B parameters in F32 format. It needs substantial
system memory. A low-memory laptop may not be able to load it locally.
"""

import argparse

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "untoldideas/Adaptive-Reasoning-Intelligence-v2"


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Adaptive Reasoning Intelligence v2.")
    parser.add_argument("--prompt", required=True, help="User prompt to send to ARI.")
    parser.add_argument("--max-new-tokens", type=int, default=512)
    parser.add_argument("--model-id", default=MODEL_ID, help="Hugging Face model ID or local path.")
    args = parser.parse_args()

    if args.max_new_tokens < 1:
        parser.error("--max-new-tokens must be greater than zero")

    print(f"Loading tokenizer: {args.model_id}")
    tokenizer = AutoTokenizer.from_pretrained(args.model_id)

    print(f"Loading model: {args.model_id}")
    model = AutoModelForCausalLM.from_pretrained(
        args.model_id,
        torch_dtype="auto",
        device_map="auto",
    )
    model.eval()

    messages = [{"role": "user", "content": args.prompt}]
    input_ids = tokenizer.apply_chat_template(
        messages,
        add_generation_prompt=True,
        tokenize=True,
        return_tensors="pt",
    )

    input_ids = input_ids.to(model.device)
    with torch.inference_mode():
        output_ids = model.generate(
            input_ids,
            max_new_tokens=args.max_new_tokens,
            do_sample=False,
        )

    generated_ids = output_ids[0, input_ids.shape[-1]:]
    answer = tokenizer.decode(generated_ids, skip_special_tokens=True)
    print("\nARI response:\n")
    print(answer.strip())


if __name__ == "__main__":
    main()
