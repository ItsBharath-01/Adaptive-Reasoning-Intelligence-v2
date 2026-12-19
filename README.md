# Adaptive Reasoning Intelligence (ARI) v2

Adaptive Reasoning Intelligence (ARI) is an experimental fine-tuned large language model based on **Qwen3-4B-Base**. The project explores preference-based optimization to improve response quality, reasoning, instruction following, and problem-solving.

## Model highlights

- **Base model:** Qwen3-4B-Base
- **Fine-tuning approach:** Direct Preference Optimization (DPO)
- **Best reported result:** 91.67% AutoScientist win rate
- **Model weights:** Hosted on Hugging Face and Kaggle

The 91.67% figure is the result reported by the AutoScientist training/evaluation platform. It should not be interpreted as an independently verified score on a private benchmark or as a guarantee of performance on every task.

## Model downloads

- **Hugging Face:** [Adaptive-Reasoning-Intelligence-v2](https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2)
- **Kaggle:** [Adaptive Reasoning Intelligence](https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence)

The model weights are hosted on these model platforms rather than duplicated in this GitHub repository.

## Project goals

1. Improve multi-step reasoning and problem-solving.
2. Encourage higher-quality responses through preference optimization.
3. Explore the effects of dataset quality and training configurations.
4. Record experiments and evaluation outcomes transparently.
5. Make the resulting model accessible for research and experimentation.

## Training overview

The project uses curated preference data containing preferred and less-preferred response pairs. DPO training optimizes the model to assign greater preference to the selected responses while retaining the base model's language capabilities.

Training experiments explored configuration choices such as training duration, learning rate, and parameter-efficient versus full-model fine-tuning. Exact experiment settings vary by run. Refer to the published model artifacts and accompanying experiment records for the configuration associated with a particular checkpoint.

## Evaluation

The best reported AutoScientist win rate among the project experiments is **91.67%**. Other runs produced different results, which highlights the importance of comparing checkpoints using a consistent evaluation setup.

For meaningful comparisons, record the model checkpoint, dataset/split, evaluation version, number of trials, and configuration. Results from different evaluation settings should not be treated as directly comparable.

## Repository contents

- `README.md`: Project overview and model links.
- `MODEL_CARD.md`: Model purpose, intended use, limitations, and evaluation notes.
- `TRAINING.md`: Summary of the training approach and reproducibility guidance.

## Responsible use

ARI is an experimental research model. Its outputs may be inaccurate, incomplete, biased, or unsuitable for high-stakes decisions. Verify important information independently. Do not use the model as the sole basis for medical, legal, financial, safety-critical, or other consequential decisions.

## Acknowledgements

This project builds on the Qwen model family and the open-source machine learning ecosystem.

## License

Check the base model's license and the terms attached to the hosted model artifacts before redistributing model weights or derivatives. See the model card for additional notes.
