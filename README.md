# Adaptive Reasoning Intelligence (ARI) v2

Adaptive Reasoning Intelligence (ARI) v2 is an experimental fine-tuned language model based on **Qwen3-4B-Base**. The project explores model fine-tuning and evaluation for reasoning, problem-solving, and instruction following.

## Model highlights

- **Base model:** Qwen3-4B-Base
- **Model format on Hugging Face:** Safetensors, 4B parameters, F32 (as displayed on the model page)
- **Training method for the published checkpoint:** Not yet independently confirmed from the public model card or complete run configuration
- **Best reported AutoScientist result:** 91.67% win rate
- **Model weights:** Hosted on Hugging Face and Kaggle

The Hugging Face repository currently has no model card describing the training recipe. The public repository metadata identifies the model as a Qwen3 safetensors model, but does not establish that DPO or another preference-optimization method was used. This project therefore does **not** claim that the published checkpoint was trained with DPO.

The 91.67% figure is the result reported by the AutoScientist platform. It is not an independently verified score on the separate private 250-question benchmark.

## Model downloads

- **Hugging Face:** [Adaptive-Reasoning-Intelligence-v2](https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2)
- **Kaggle:** [Adaptive Reasoning Intelligence](https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence)

The model weights are hosted on these model platforms rather than duplicated in this GitHub repository. See [MODEL_DOWNLOAD.md](MODEL_DOWNLOAD.md) for the download script.

## Project goals

1. Experiment with fine-tuning a compact language model.
2. Study reasoning, problem-solving, and instruction-following behavior.
3. Track training configurations and checkpoint results.
4. Evaluate the published model against a clearly identified baseline.
5. Document limitations and make the model accessible for research.

## Training overview

The project history includes supervised fine-tuning (SFT) experiments on Qwen3-4B-Base. A separate, very small local DPO smoke test was also run to validate a training pipeline. That smoke test used only 8 preference pairs and 2 training steps. It was not the source of the published checkpoint's reported result.

The exact training recipe for the currently published Hugging Face checkpoint has not yet been verified against its original AutoScientist run configuration. Until that configuration is recovered, this repository does not label the published checkpoint as DPO-trained or preference-optimized. See [TRAINING.md](TRAINING.md) and [EXPERIMENTS.md](EXPERIMENTS.md).

## Benchmarking

A Google Colab runner has been used to generate responses to a private 250-question reasoning benchmark. The recorded run generated 250 responses, but the saved report showed 0 questions manually reviewed and 250 unreviewed. A scored result is therefore pending.

A paired comparison against Qwen3-4B-Base is being prepared. No performance-improvement claim should be made until both models are evaluated under the same conditions and the responses are scored consistently.

See [BENCHMARKING.md](BENCHMARKING.md) for the workflow, privacy rules, and evaluation status.

## Repository contents

- `MODEL_CARD.md`: Model purpose, intended use, limitations, and known provenance.
- `TRAINING.md`: Verified training information and unresolved details.
- `EXPERIMENTS.md`: Recorded training experiments.
- `BENCHMARKING.md`: Private benchmark workflow and current status.
- `MODEL_DOWNLOAD.md`: Instructions for downloading the published checkpoint.
- `download_model.py`: Hugging Face model download script.
- `inference.py`: Local inference entry point.
- `examples/`: Basic inference example.
- `data/README.md`: Dataset handling and provenance notes.

## Responsible use

ARI is an experimental research model. Its outputs may be inaccurate, incomplete, or biased. Verify important information independently. Do not use the model as the sole basis for medical, legal, financial, safety-critical, or other consequential decisions.

## Base model and licensing

ARI is derived from Qwen3-4B-Base. Review the base model's license and the terms attached to the hosted model artifacts before using or redistributing the weights.
