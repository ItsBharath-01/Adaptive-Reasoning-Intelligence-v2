# Run ARI v2

The published checkpoint is available from [Hugging Face](https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2).

## Requirements

Install the inference dependencies in a suitable Python environment:

```powershell
python -m pip install -r requirements-inference.txt
```

## Run a prompt

```powershell
python inference.py --prompt "Explain the difference between supervised learning and reinforcement learning."
```

Set the generation limit:

```powershell
python inference.py --prompt "Solve 17 multiplied by 24." --max-new-tokens 256
```

The script loads the model from Hugging Face and uses the tokenizer's chat template.

## Hardware note

The Hugging Face repository currently identifies this checkpoint as a 4B-parameter F32 model. Full-precision loading requires substantial system memory. A GPU with 3 to 4 GB of available memory is not sufficient for loading the full checkpoint in GPU memory. Device mapping may place some layers on system RAM, but this still requires enough total RAM and will run more slowly.

For smaller machines, use a compatible quantized checkpoint if one is published, or run inference on a machine with sufficient memory. Do not assume that the full-precision checkpoint will run on a low-memory laptop.

## Python API

See `examples/basic_usage.py` for a minimal integration example.
