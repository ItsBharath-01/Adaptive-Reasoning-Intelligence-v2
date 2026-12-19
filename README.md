# Adaptive Reasoning Intelligence (ARI) v2

Adaptive Reasoning Intelligence (ARI) is an experimental fine-tuned large language model based on **Qwen3-4B-Base**. The project explores preference-based optimization to improve response quality, reasoning, instruction following, and problem-solving.

## Model highlights

- **Base model:** Qwen3-4B-Base
- **Fine-tuning approach:** Direct Preference Optimization (DPO)
- **Best reported training-platform result:** 91.67% AutoScientist win rate
- **Model weights:** Hosted on Hugging Face and Kaggle

The 91.67% figure is the result reported by the AutoScientist training/evaluation platform. It is not an independently verified score on a private benchmark and is not a guarantee of performance on every task.

## Model downloads

- **Hugging Face:** [Adaptive-Reasoning-Intelligence-v2](https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2)
- **Kaggle:** [Adaptive Reasoning Intelligence](https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence)

The model weights are hosted on these model platforms rather than duplicated in this GitHub repository. See [MODEL_DOWNLOAD.md](MODEL_DOWNLOAD.md) for the download script.

## Project goals

1. Improve multi-step reasoning and problem-solving.
2. Encourage higher-quality responses through preference optimization.
3. Explore the effects of dataset quality and training configurations.
4. Record experiments and evaluation outcomes transparently.
5. Make the resulting model accessible for research and experimentation.

## Training overview

The project uses curated preference data containing preferred and less-preferred response pairs. DPO training optimizes the model to assign greater preference to the selected responses.

Training experiments explored configuration choices such as training duration, learning rate, and parameter-efficient versus full-model fine-tuning. Exact settings vary by run. Refer to the experiment records for the configuration associated with a particular checkpoint.

## Benchmarking

A free Google Colab runner completed inference on 250 questions from a private ARI reasoning benchmark using a pinned model revision and a Tesla T4 GPU.

**Important:** All 250 responses were generated, but the recorded report shows 0 questions manually reviewed and 250 unreviewed. A scored benchmark result is therefore pending. The 91.67% AutoScientist result is separate from this private 250-question evaluation.

See [BENCHMARKING.md](BENCHMARKING.md) for the run details, output files, privacy rules, and next evaluation steps.

## Repository contents

- `README.md`: Project overview and model links.
- `MODEL_CARD.md`: Model purpose, intended use, limitations, and evaluation notes.
- `TRAINING.md`: Training approach and reproducibility guidance.
- `EXPERIMENTS.md`: Recorded training experiments.
- `BENCHMARKING.md`: Private 250-question benchmark workflow and current status.
- `MODEL_DOWNLOAD.md`: Instructions for downloading the published checkpoint.
- `download_model.py`: Hugging Face model download script.
- `inference.py`: Local inference entry point.
- `examples/`: Basic inference example.
- `data/README.md`: Dataset handling and provenance notes.

## Responsible use

ARI is an experimental research model. Its outputs may be inaccurate, incomplete, or biased. Verify important information independently. Do not use the model as the sole basis for medical, legal, financial, safety-critical, or other consequential decisions.

## Acknowledgements

This project builds on the Qwen model family and the open-source machine learning ecosystem.

## License

Check the base model's license and the terms attached to the hosted model artifacts before using or redistributing model weights or derivatives. See the model card for additional notes.
