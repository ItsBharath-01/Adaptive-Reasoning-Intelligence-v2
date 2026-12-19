# Training Overview

## Approach

Adaptive Reasoning Intelligence (ARI) v2 explores preference-based fine-tuning of Qwen3-4B-Base using Direct Preference Optimization (DPO).

DPO trains a model using pairs of responses:
- Chosen response: the preferred answer.
- Rejected response: the less-preferred answer.

The objective is to make the model favor higher-quality responses according to the preference data.

## Workflow

1. Prepare and inspect preference datasets.
2. Filter and validate preference pairs.
3. Configure the base model and training parameters.
4. Run DPO fine-tuning experiments.
5. Evaluate checkpoints using the selected platform evaluation.
6. Compare results and retain the strongest checkpoint.

## Experiment tracking

Record the following for each run:
- Base model and checkpoint
- Dataset version and split
- Number of training examples
- Epoch count and learning rate
- LoRA settings, if used
- Evaluation protocol and version
- Number of evaluation trials
- Result and relevant limitations

Training settings differ across experiments. Consult the records for the exact checkpoint before reproducing a run.

## Reported result

The strongest reported experiment achieved a 91.67% AutoScientist win rate. This is a platform-reported result and should not be presented as an independently verified private benchmark score.

## Reproducibility

For a reproducible comparison, use the same dataset split, training configuration, model checkpoint, and evaluation protocol. Document any differences between runs.
