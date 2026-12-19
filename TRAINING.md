# Training Overview

## Base model

The project uses Qwen3-4B-Base as its starting model.

## Verified project training history

The available experiment records include supervised fine-tuning (SFT) experiments. One recorded ARI v2 SFT checkpoint used:

- Epochs: 5
- Learning rate: 0.00001
- Training steps: 1,615
- Training loss: 0.5725
- Evaluation loss: 0.8267

These values describe that recorded SFT experiment. They should only be attributed to the published Hugging Face checkpoint if its original run ID and artifact provenance confirm the match.

## DPO pipeline smoke test

A separate local DPO smoke test was recorded:

- Experiment directory: `experiments/exp01_dpo_lora_r16`
- Input file: `data/dpo_train.jsonl`
- Preference pairs: 8
- Training steps: 2
- Runtime: 11.95 seconds
- Loss: approximately 0.6940
- Adapter output: `experiments/exp01_dpo_lora_r16/final_adapter`

This was a small pipeline validation. It was not a full model-training experiment and is not evidence that the published ARI v2 checkpoint was trained with DPO.

## Published checkpoint: unresolved training details

The Hugging Face model page currently exposes a 4B-parameter Qwen3 safetensors artifact but does not provide a model card or complete training configuration. The exact training method for this specific published checkpoint must be verified using the original AutoScientist run configuration, training logs, and checkpoint lineage.

Until those records are checked, do not describe the published checkpoint as DPO-trained, RLHF-trained, or preference-optimized.

## Reported evaluation result

The project reports a 91.67% win rate from the AutoScientist platform. This is a platform-reported result. It must not be presented as a score from the separate private 250-question benchmark.

## Reproducibility checklist

For the published run, preserve and document:

- Base model and exact revision
- Training method and trainer configuration
- Dataset IDs, versions, and splits
- Number of training examples
- Epoch count, learning rate, and optimizer
- LoRA settings, if used
- AutoScientist run ID and evaluation protocol
- Checkpoint artifact name and checksum

Do not fill missing fields by borrowing settings from a different experiment.
