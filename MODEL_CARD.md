# Model Card: Adaptive Reasoning Intelligence (ARI) v2

## Overview

Adaptive Reasoning Intelligence (ARI) v2 is an experimental fine-tuned language model based on Qwen3-4B-Base. The project investigates reasoning, problem-solving, and instruction-following behavior in a compact language model.

## Model details

- Model name: Adaptive Reasoning Intelligence v2
- Base model: Qwen3-4B-Base
- Hugging Face format: Safetensors, 4B parameters, F32 as displayed on the model page
- Reported AutoScientist result: 91.67% win rate
- Model hosting:
  - https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2
  - https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence

## Training method and provenance

The public Hugging Face repository includes a model card and release documentation. Its visible artifact metadata identifies a Qwen3 Safetensors model, but does not by itself establish the training algorithm or exact training recipe.

The project history contains supervised fine-tuning (SFT) experiments. It also contains a separate local DPO pipeline smoke test with 8 preference pairs and 2 training steps. That smoke test validated pipeline execution only. It is not evidence that the published checkpoint was trained using DPO.

Therefore, the published checkpoint's exact training method remains unverified until the original AutoScientist run configuration and training logs are checked. This model card does not claim DPO, RLHF, or preference optimization for the published checkpoint.

## Intended use

The model is intended for research, experimentation, and evaluation of language-model reasoning and instruction-following behavior. Users should independently test it on tasks relevant to their application.

## Evaluation

The project reports a 91.67% win rate from the AutoScientist platform. This is a platform-reported result, not an independently verified score on the separate private 250-question benchmark.

A separate 250-question benchmark run generated responses, but the saved report showed zero manually reviewed answers. A scored result from that benchmark remains pending.

## Limitations and risks

- The model may produce incorrect or fabricated information.
- Reasoning quality can vary across domains and prompt styles.
- The model may reflect biases present in its base model or training data.
- The AutoScientist win rate does not establish performance on all tasks.
- The exact training recipe for the published checkpoint has not yet been verified.
- The model has not been established as safe for high-stakes use.

## Responsible use

Do not rely on ARI as the sole source for medical, legal, financial, safety-critical, or other consequential decisions. Verify outputs with reliable sources and qualified professionals where appropriate.

## Base model and licensing

ARI is derived from Qwen3-4B-Base. Review the base model's license and the terms on the Hugging Face and Kaggle model pages before using or redistributing the weights.
