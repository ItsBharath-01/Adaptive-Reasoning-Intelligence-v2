# Model Card: Adaptive Reasoning Intelligence (ARI) v2

## Overview

Adaptive Reasoning Intelligence (ARI) v2 is an experimental fine-tuned language model based on Qwen3-4B-Base. It was developed to explore preference optimization for reasoning, problem-solving, instruction following, and response quality.

## Model details

- Model name: Adaptive Reasoning Intelligence v2
- Base model: Qwen3-4B-Base
- Fine-tuning method: Direct Preference Optimization (DPO)
- Best reported AutoScientist win rate: 91.67%
- Model hosting:
  - https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2
  - https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence

## Intended use

The model is intended for research, experimentation, and evaluation of language-model reasoning and instruction-following behavior. Users should independently test it on tasks relevant to their application.

## Training summary

The training workflow used preference pairs with chosen and rejected responses. DPO was used to optimize the model toward preferred responses. Experiments considered dataset quality and training hyperparameters, including learning rate, epoch count, and LoRA-related settings.

Exact settings depend on the checkpoint. Do not assume every published checkpoint used identical training settings.

## Evaluation

The best reported result was a 91.67% win rate on the AutoScientist platform. This is a platform-reported result. It is not an independently verified private benchmark score. Evaluation outcomes depend on the evaluation dataset, protocol, and checkpoint.

## Limitations and risks

- The model may produce incorrect or fabricated information.
- Reasoning quality can vary across domains and prompt styles.
- The model may reflect biases present in its base model or training data.
- The reported win rate does not establish performance on all tasks.
- The model has not been established as safe for high-stakes use.

## Responsible use

Do not rely on ARI as the sole source for medical, legal, financial, safety-critical, or other consequential decisions. Verify outputs with reliable sources and qualified professionals where appropriate.

## Base model and licensing

ARI is derived from Qwen3-4B-Base. Review the base model's license and the terms on the Hugging Face and Kaggle model pages before using or redistributing the weights.
