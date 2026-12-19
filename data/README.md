# Dataset Documentation

This directory is reserved for dataset manifests, schemas, and reproducibility notes.

## Data currently documented

- Earlier SFT dataset: `expert_roleplay_qa`, 90,681 examples.
- Local DPO smoke-test input: `dpo_train.jsonl`, 8 preference pairs.

These datasets belong to different experiments. Do not treat the 8-pair smoke-test file as the training dataset for the published 91.67% checkpoint.

## Dataset policy

- Do not commit private, restricted, or personally identifiable data.
- Do not commit raw datasets unless their license explicitly permits redistribution.
- Keep large training datasets outside Git.
- Record the dataset source, license, version, preprocessing steps, split sizes, and checksums in a manifest.
- Use stable example IDs when documenting train, validation, and test splits.
- Check for duplicate examples and train/evaluation leakage before training.

## Missing provenance

The full dataset contents and complete dataset manifest for the published AutoScientist run have not yet been added. Add those records only after verifying the original source and permissions.
