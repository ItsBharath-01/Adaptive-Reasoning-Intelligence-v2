# Adaptive Reasoning Intelligence (ARI)

Adaptive Reasoning Intelligence (ARI) is an experimental model-development project focused on reasoning, problem-solving, instruction following, and language-model research.

## Published model releases

| Release | Platform | Link | Notes |
|---|---|---|---|
| ARI v2 | Hugging Face | https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2 | Qwen3-based, approximately 4B parameters, Safetensors, F32. |
| ARI v3 | Kaggle | https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence-v3 | Separate Kaggle release. Select the `ari-v3-full-f32` variation for the ARI v3 full-parameter checkpoint. |

The ARI v2 and ARI v3 releases are separate artifacts. Check the model card and selected variation before loading a checkpoint.

## ARI v2 model information

- Base model: Qwen/Qwen3-4B-Base
- Architecture family: Qwen3
- Artifact format: Safetensors
- Parameter scale: approximately 4B
- Published tensor precision: F32
- Reported AutoScientist result: 91.67% win rate

The 91.67% figure is a result reported by the AutoScientist platform. It is not a general accuracy score or an independently verified result across tasks.

The exact training recipe for the published checkpoint has not been independently confirmed from the complete original run configuration. See the model card and experiment records for the available provenance.

## Training history

The project history includes supervised fine-tuning experiments on Qwen3-4B-Base. A separate, small local DPO pipeline smoke test checked pipeline execution using eight preference pairs and two training steps. That smoke test does not establish that the published checkpoint was trained with DPO.

See [TRAINING.md](TRAINING.md) and [EXPERIMENTS.md](EXPERIMENTS.md) for documented training information.

## Model usage

For ARI v2, see [MODEL_DOWNLOAD.md](MODEL_DOWNLOAD.md), [INFERENCE.md](INFERENCE.md), and [download_model.py](download_model.py).

For ARI v3, use the published [Kaggle model page](https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence-v3). Select the required framework and variation. The full-parameter ARI v3 checkpoint is published as `ari-v3-full-f32`.

## Repository contents

- `MODEL_CARD.md`: Model purpose, provenance, and limitations.
- `TRAINING.md`: Available training information and unresolved details.
- `EXPERIMENTS.md`: Recorded development experiments.
- `MODEL_DOWNLOAD.md`: Instructions for downloading ARI v2.
- `download_model.py`: Hugging Face model download script.
- `INFERENCE.md`: Local inference instructions.
- `inference.py`: Local inference entry point.
- `examples/`: Basic usage examples.
- `data/README.md`: Dataset handling and provenance policy.
- `LICENSING.md`: Current license and redistribution review.

## Responsible use

ARI is an experimental research model. Its outputs may be inaccurate, incomplete, or biased. Verify important information independently. Do not use the model as the sole basis for medical, legal, financial, safety-critical, or other consequential decisions.

## License and redistribution status

No repository-wide license is currently declared. Do not assume that ARI's source code, model weights, training data, or hosted artifacts share one license.

The upstream Qwen3-4B-Base repository identifies its model under Apache License 2.0. This establishes the published upstream license for the base model, subject to its conditions. It does not, by itself, establish that every ARI artifact, dataset, training contribution, or platform-produced component is cleared for redistribution under Apache 2.0.

Adaption's public platform description says customers own their resulting model weights and can export checkpoints. The specific account terms, applicable agreement, and permissions for this particular AutoScientist run have not been verified. Ownership language alone does not establish the license under which third parties may redistribute the checkpoint.

The Kaggle ARI v3 variation currently displays Apache 2.0 metadata. Treat that label as unverified until the rights for the complete checkpoint and all included materials are confirmed. Do not use it as proof of redistribution permission.

See [LICENSING.md](LICENSING.md) for the evidence reviewed and the remaining checks. Until those checks are complete, do not add an Apache 2.0 LICENSE file or represent the complete ARI project or checkpoint as Apache-2.0 licensed.
