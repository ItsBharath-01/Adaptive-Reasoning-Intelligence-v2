# Model Card: Adaptive Reasoning Intelligence (ARI) v2

## Overview

Adaptive Reasoning Intelligence (ARI) v2 is an experimental fine-tuned language model based on Qwen3-4B-Base. The project investigates reasoning, problem-solving, and instruction-following behavior in a compact language model.

## Model details

- Model name: Adaptive Reasoning Intelligence v2
- Base model: Qwen3-4B-Base
- Architecture family: Qwen3
- Hugging Face format: Safetensors
- Parameter scale: approximately 4B
- Tensor precision shown on the model page: F32
- Reported AutoScientist result: 91.67% win rate
- Model repository: https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2
- Separate Kaggle release: https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence-v3

The 91.67% figure is a result reported by the AutoScientist platform. It is not a general accuracy score and does not establish performance across unrelated tasks.

## Training method and provenance

The public model repository identifies a Qwen3 Safetensors model. Visible artifact metadata does not by itself establish the exact training algorithm or complete training recipe.

The project history contains supervised fine-tuning experiments. It also contains a separate local DPO pipeline smoke test using eight preference pairs and two training steps. That smoke test validated pipeline execution only. It is not evidence that the published checkpoint was trained using DPO.

The exact training recipe for the published checkpoint remains unverified until the original run configuration and training logs are checked. This model card does not claim DPO, RLHF, or preference optimization for the published checkpoint.

## Intended use

The model is intended for research, experimentation, and development involving language generation, reasoning-oriented prompts, and instruction following. Users should test it on tasks relevant to their application.

## Limitations and risks

- The model may produce incorrect or fabricated information.
- Reasoning quality varies across domains and prompt styles.
- The model may reflect biases present in its base model or training data.
- The reported AutoScientist win rate does not establish performance on all tasks.
- The exact training recipe for the published checkpoint has not been independently verified.
- The model has not been established as safe for high-stakes use.

## Responsible use

Do not rely on ARI as the sole source for medical, legal, financial, safety-critical, or other consequential decisions. Verify outputs with reliable sources and qualified professionals where appropriate.

## Base model and licensing

ARI v2 is derived from Qwen3-4B-Base. Review the base model license and the terms on the Hugging Face and Kaggle model pages before using or redistributing the weights. Review ARI v3 licensing and provenance separately.
