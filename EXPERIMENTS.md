# ARI Experiment Record

This file separates the main published checkpoint from earlier development and smoke-test experiments. Do not combine their metrics.

## Published 91.67% checkpoint

| Field | Recorded value |
|---|---|
| Project | Adaptive Reasoning Intelligence v2 |
| Base model | `Qwen/Qwen3-4B-Base` |
| Training platform | AutoScientist / Adaption Labs |
| Run ID | `5482a75c-20d8-4c0f-ae52-121c8dd8b948` |
| Dataset ID | `837fdbc7-476d-4668-a85e-689a102a7e83` |
| Training date | 2026-12-17 |
| Reported win rate | 91.67% |
| Checkpoint archive | `ARI_91.67_checkpoint.tgz` |
| Archive size | 14,914,698,890 bytes |
| SHA-256 | `8960a0bd82271d447f207eb5a8df190aafca6799cb0dd3b4dff4b3567c4cdf19` |
| Model format | Full Qwen3ForCausalLM checkpoint, not a LoRA adapter |

The 91.67% result is the score reported by the AutoScientist evaluation platform. It is not an independently verified private benchmark result. Keep this qualification whenever quoting the score.

### Published artifacts

- Hugging Face: https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2
- Kaggle: https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence

## Earlier SFT experiments

The following results belong to earlier supervised fine-tuning experiments. They are not the 91.67% AutoScientist result.

### ARI v1 SFT LoRA

- Base model: `Qwen/Qwen3-4B-Base`
- Dataset: `expert_roleplay_qa`
- Dataset size: 90,681 examples
- LoRA rank: 16
- LoRA alpha: 32
- Epochs: 3
- Learning rate: 0.0003
- LoRA dropout: 0
- Scheduler: cosine
- Warmup ratio: 0.1
- Train on inputs: false
- Training steps: 969
- Evaluation loss: 0.8501

### ARI v2 SFT checkpoint

- Base model: `Qwen/Qwen3-4B-Base`
- Epochs: 5
- Learning rate: 0.00001
- Training steps: 1,615
- Training loss: 0.5725
- Evaluation loss: 0.8267

The recorded evaluation loss decreased to 0.8027 and later rose to 0.8267, indicating that additional training did not improve that evaluation metric in the later epoch.

## DPO development smoke test

A separate local DPO smoke test was recorded to validate the training pipeline. It was not a leaderboard-ready run.

- Experiment directory: `experiments/exp01_dpo_lora_r16`
- Input file: `data/dpo_train.jsonl`
- Preference pairs: 8
- Training steps: 2
- Runtime: 11.95 seconds
- Loss: approximately 0.6940
- Adapter output: `experiments/exp01_dpo_lora_r16/final_adapter`
- Probe generation speed: approximately 6.10 tokens/second

This small smoke test only validated that the pipeline executed. Do not present it as evidence of model quality or as the source of the 91.67% result.

## Reproducibility notes

The exact full configuration and dataset contents for the published AutoScientist run are not included in this repository yet. Add them only after verifying the original run records. Do not reconstruct missing hyperparameters from the separate SFT or local DPO experiments.
