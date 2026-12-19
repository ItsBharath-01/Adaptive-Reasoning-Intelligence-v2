# ARI v2 Benchmarking

## Free Colab benchmark runner

The project includes a Google Colab workflow that runs the pinned ARI v2 checkpoint against a private 250-question reasoning benchmark.

The runner performs inference only. It does not fine-tune, modify, or upload model weights.

### Pinned inputs

| Item | Value |
|---|---|
| Model repository | `untoldideas/Adaptive-Reasoning-Intelligence-v2` |
| Model revision | `06200e9ecd4d40fb988415966956295549bab1e0` |
| Dataset repository | `untoldideas/ARI-Reasoning-Benchmark-250` |
| Dataset file | `data/ari_benchmark_250.jsonl` |
| Expected questions | 250 |
| Detected question field | `prompt` |
| Detected ID field | `id` |
| Detected reference field | `reference_answer` |
| Runtime used | Google Colab Tesla T4 GPU |
| Generation | Greedy/deterministic, max 512 new tokens |

The dataset is private. Do not publish its questions, reference answers, or raw benchmark outputs without explicit authorization.

## Completed run status

The recorded Colab run successfully:

1. Authenticated to Hugging Face as the expected project account.
2. Downloaded the private benchmark dataset.
3. Validated 250 unique, non-empty questions and IDs.
4. Loaded the pinned ARI v2 revision as a `Qwen3ForCausalLM` model with 4,022,468,096 parameters.
5. Generated a response for all 250 questions.
6. Created a human-review CSV and an evaluation report.

### Important evaluation status

The run generated 250 responses, but the saved evaluation report records:

- Reviewed questions: 0
- Unreviewed questions: 250
- Status: Pending human review

Therefore, this run does not yet establish a benchmark accuracy, average score, or pass rate. The human-review CSV must be completed before reporting a scored result. Do not describe the 250-response generation run as a 250-question benchmark score.

## Output artifacts

The Colab runner packages these files:

- `ari_responses.jsonl`: generated ARI responses with question IDs.
- `human_review.csv`: response review sheet with blank manual score fields.
- `evaluation_report.json`: evaluation status and summary.
- `run_manifest.json`: model revision, dataset identity, question count, and run metadata.

The ZIP is created in the Colab session for download. The notebook does not publish the outputs.

## Human review procedure

1. Keep the private benchmark and generated responses in an access-controlled location.
2. Review each response against the question and reference answer.
3. Enter a score in `manual_score` using the declared scale.
4. Keep `max_score` consistent across the evaluation.
5. Add reviewer notes for incorrect, incomplete, or unsupported answers.
6. Save the CSV and rerun the notebook's manual evaluation cell.
7. Report the number of reviewed questions, scoring rubric, mean score, and percentage. Include the number of unreviewed questions.

Do not let the model score its own responses. Use independent human review or a separately validated evaluator.

## Next evaluation milestone

Before claiming an ARI benchmark score, complete the 250-row human review. A fair ARI-versus-base-model comparison should then use the same private question set, prompt format, generation settings, scoring rubric, and reviewer process for both checkpoints.

## Privacy and reproducibility

- Keep the benchmark dataset private.
- Never commit Hugging Face tokens or other credentials.
- Do not upload private benchmark questions or answers to this public repository.
- Preserve the model revision and dataset version used for each run.
- Keep raw responses private unless their release is approved.
- Record any changes to generation settings or evaluation criteria.
