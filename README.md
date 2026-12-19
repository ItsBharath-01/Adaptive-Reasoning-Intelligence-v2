# Adaptive Reasoning Intelligence (ARI)

Adaptive Reasoning Intelligence (ARI) is an experimental model-development project focused on reasoning, problem-solving, instruction following, and reproducible evaluation.

## Published model releases

| Release | Platform | Link | Notes |
|---|---|---|---|
| ARI v2 | Hugging Face | [Adaptive-Reasoning-Intelligence-v2](https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2) | Qwen3-based, 4B parameters, Safetensors, F32. |
| ARI v3 | Kaggle | [Adaptive Reasoning Intelligence v3](https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence-v3) | Separate Kaggle model release. Check its model card and variation details for the exact checkpoint configuration. |

The ARI v2 Hugging Face page currently identifies the artifact as a 4B-parameter Qwen3 Safetensors model with F32 tensor type. At the time this repository documentation was checked, the Hugging Face page displayed “No model card.” Add a complete model card there before treating the release documentation as submission-ready.

## ARI v2 model information

- **Base model:** [Qwen/Qwen3-4B-Base](https://huggingface.co/Qwen/Qwen3-4B-Base)
- **Model repository:** [untoldideas/Adaptive-Reasoning-Intelligence-v2](https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2)
- **Artifact format:** Safetensors
- **Parameter scale:** 4B
- **Tensor type:** F32
- **Training method for the published checkpoint:** Not independently confirmed from the public model card or complete original run configuration.
- **Best reported AutoScientist result:** 91.67% win rate.

The 91.67% figure is the result reported by the AutoScientist platform. It is not an independently verified score on the separate private 250-question benchmark.

The public Hugging Face metadata identifies the artifact as a Qwen3 Safetensors model. It does not establish that DPO or another preference-optimization method was used. This project therefore does **not** claim that the published ARI v2 checkpoint was trained with DPO.

## Training and evaluation status

The project history includes supervised fine-tuning (SFT) experiments on Qwen3-4B-Base. A separate, very small local DPO smoke test was run to validate a training pipeline. That smoke test used only 8 preference pairs and 2 training steps. It was not the source of the published checkpoint's reported result.

The exact training recipe for the published ARI v2 checkpoint has not yet been verified against its original AutoScientist run configuration. Until that configuration is recovered, this repository does not label the published checkpoint as DPO-trained or preference-optimized. See [TRAINING.md](TRAINING.md) and [EXPERIMENTS.md](EXPERIMENTS.md).

A separate private 250-question reasoning benchmark generated 250 responses. The saved report recorded 0 manually reviewed questions and 250 unreviewed questions. A scored benchmark result is therefore pending.

A paired comparison against Qwen3-4B-Base is being prepared. No performance-improvement claim should be made until both models are evaluated under the same conditions and responses are scored consistently.

## Model usage

For ARI v2, see [MODEL_DOWNLOAD.md](MODEL_DOWNLOAD.md) and [download_model.py](download_model.py).

For ARI v3, use the published [Kaggle model page](https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence-v3). Select the required framework and variation on that page. Do not assume ARI v3 uses the same weights or training configuration as ARI v2.

## Repository contents

- `MODEL_CARD.md`: Model purpose, intended use, limitations, and known provenance.
- `TRAINING.md`: Verified training information and unresolved details.
- `EXPERIMENTS.md`: Recorded training experiments.
- `BENCHMARKING.md`: Private benchmark workflow and current status.
- `MODEL_DOWNLOAD.md`: Instructions for downloading the ARI v2 checkpoint.
- `download_model.py`: Hugging Face model download script.
- `inference.py`: Local inference entry point.
- `examples/`: Basic inference example.
- `data/README.md`: Dataset handling and provenance notes.

## Responsible use

ARI is an experimental research model. Its outputs may be inaccurate, incomplete, or biased. Verify important information independently. Do not use the model as the sole basis for medical, legal, financial, safety-critical, or other consequential decisions.

## Base model and licensing

ARI v2 is based on [Qwen3-4B-Base](https://huggingface.co/Qwen/Qwen3-4B-Base). Review the base model's license and the terms attached to each hosted model artifact before using or redistributing the weights. Check the license and provenance of ARI v3 separately.
