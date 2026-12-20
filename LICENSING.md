# ARI License and Redistribution Review

Review status: PARTIALLY VERIFIED. Official competition terms located. ARI-specific checkpoint and dataset rights still require artifact-level verification.

Last reviewed: 2026-12-20

## Scope

This review covers the ARI v2 GitHub/Hugging Face release and the separate ARI v3 Kaggle release. It distinguishes the upstream base-model license, platform ownership statements, checkpoint redistribution rights, training-data rights, and repository source-code licensing.

This is a documentation review, not legal advice.

## Findings

### 1. Upstream base model: Qwen3-4B-Base

Status: Upstream license identified.

The official Hugging Face repository for [Qwen/Qwen3-4B-Base](https://huggingface.co/Qwen/Qwen3-4B-Base) displays the license identifier `apache-2.0` and includes a [LICENSE file](https://huggingface.co/Qwen/Qwen3-4B-Base/blob/main/LICENSE).

The retrieved license text is Apache License 2.0. Its redistribution section permits distribution of the work and derivative works when the stated conditions are met. These include providing a copy of the license, marking modified files, and retaining applicable notices.

This finding applies to the upstream Qwen work under that license. It does not automatically clear unrelated data, platform terms, or other materials incorporated into an ARI release.

### 2. Adaption / AutoScientist and Challenge terms

Status: Public ownership statements and public Challenge terms located. Applicability of the located Challenge terms to this December 2026 run is not established.

Adaption's public [platform description](https://adaptionlabs.ai/info/what-is-adaption) states that customers retain ownership of their data, training recipes, and resulting model weights. A newer public [AutoScientist product explanation](https://adaptionlabs.ai/info/fine-tune-a-custom-ai-model-without-an-ml-research-team) describes resulting checkpoints as 100% customer-owned. These statements support Adaption's stated ownership model, but ownership is not the same as an express grant to redistribute a particular checkpoint under Apache 2.0 or another specific license.

The official [AutoScientist Challenge Terms & Conditions](https://adaptionlabs.ai/autoscientist-challenge) contain additional, directly relevant clauses:

- Clause 4.1 requires accepted entrants to publish both the adapted fine-tuning dataset and trained model weights publicly to Hugging Face and Kaggle, and to credit AutoScientist.
- Clause 8.1 requires submissions to be open-sourced under a license approved by Adaption, giving CC BY 4.0 and Apache 2.0 as examples.
- Clause 8.2 expressly includes both the adapted fine-tuning dataset and trained model weights.
- The participant warranties require the entrant to have all necessary rights to submit and open-source both the dataset and model weights.
- Clause 13.4 says the Challenge terms constitute the entire agreement between participants and Adaption in relation to the Competition; clause 13.2 permits amendments with reasonable notice.

Important scope limitation: the located Challenge terms describe a competition period in June-July 2026, while the recorded ARI AutoScientist run is dated December 17, 2026. I have not established that this is the same competition or that those terms govern this run. Do not treat clauses 4.1 and 8.1-8.2 as binding on this ARI release until the user's accepted entry and applicable terms version are confirmed. Even if applicable, these clauses establish a publication requirement and require the entrant to possess third-party rights; they do not prove that every file qualifies for a chosen license. The accepted entry, written license approval, and run-specific account/service terms remain unverified.

The public platform ownership statements are relevant evidence of Adaption's stated ownership policy. They do not, by themselves, establish the exact license grant or clear upstream, dataset, and other third-party rights. The Challenge terms are retained as a potentially relevant source, not assumed to govern this December run.

### 3. Kaggle ARI v3 metadata

Status: Metadata observed, legal permission not established.

The live Kaggle variation `ari-v3-full-f32` was inspected on 2026-12-20. Its current metadata reports `licenseName: Apache 2.0`, `fineTunable: false`, and identifies Qwen/Qwen3-4B-Base as the external base model. The variation's `trainingData` metadata field was empty, although its overview text names Adaption dataset ID `837fdbc7-476d-4668-a85e-689a102a7e83`.

The Apache 2.0 label is currently unsubstantiated by a completed artifact-level rights audit. Do not treat it as proof of redistribution rights. The connected Kaggle integration exposed a read action for this variation but no supported metadata-update action in this workflow, so the label has not been changed. Once rights are verified, update it to the approved license, or remove the unsupported declaration if Kaggle permits.

### 4. ARI repository source code

Status: No repository-wide license file found during this review.

The GitHub repository did not contain a root `LICENSE` file when checked. Do not add an Apache 2.0 license file until the intended scope is clear and the author has confirmed the license for original repository code.

The license for original source code should be considered separately from the license for model weights.

### 5. Training data and other included materials

Status: Not audited. Dataset identifier found, but the dataset contents and license remain unverified.

The Kaggle model variation's live metadata returned an empty `trainingData` list. Its overview names Adaption dataset ID `837fdbc7-476d-4668-a85e-689a102a7e83`, but that identifier alone does not identify a publicly accessible dataset repository or establish its license. No complete dataset manifest, source list, license inventory, or redistribution permission evidence was available in the model variation metadata.

The Challenge terms require entrants to publish the adapted fine-tuning dataset and warrant that they have the necessary rights. That is not a substitute for checking each source dataset and any generated or augmented examples. Audit the actual dataset export, source datasets, synthetic/augmented content, preference pairs, and any third-party assets. Do not redistribute dataset files until each component's license and terms permit it.

## Release decision

Until the unresolved checks below are completed:

- Do not declare the complete ARI repository or checkpoint as Apache-2.0 licensed.
- Do not add a root Apache 2.0 LICENSE file.
- Do not rely on the Kaggle Apache 2.0 metadata as authorization.
- Do not claim that the full ARI v2 or ARI v3 checkpoint is cleared for redistribution.
- Keep upstream Qwen attribution and license notices with any distribution of Qwen-derived materials, as required by the upstream license.
- Keep source-code licensing, model-weight licensing, and dataset licensing as separate decisions.

## Required evidence to close the review

1. Preserve the exact Challenge terms version and evidence of acceptance for the participant entry, and obtain any Adaption approval of the intended license.
2. Ask Adaption to confirm in writing that the specific full-parameter checkpoint from run `5482a75c-20d8-4c0f-ae52-121c8dd8b948` may be redistributed publicly, and under which approved license.
3. Obtain the complete dataset export and manifest for dataset ID `837fdbc7-476d-4668-a85e-689a102a7e83`, including source datasets and per-source licenses.
4. Verify the checkpoint lineage and exact files included in the Hugging Face and Kaggle releases.
5. Audit all training data and third-party materials for redistribution rights, including generated or augmented data and tokenizer/configuration files where applicable.
6. Confirm required Qwen copyright, license, attribution, and modification notices are preserved.
7. Decide separately whether and how to license original ARI source code.
8. Only after these checks, update Hugging Face metadata, Kaggle variation metadata, and repository licensing files consistently.

## Sources reviewed

- Qwen3-4B-Base model page: https://huggingface.co/Qwen/Qwen3-4B-Base
- Qwen3-4B-Base LICENSE: https://huggingface.co/Qwen/Qwen3-4B-Base/blob/main/LICENSE
- Adaption public platform description: https://adaptionlabs.ai/info/what-is-adaption
- Adaption AutoScientist checkpoint ownership statement: https://adaptionlabs.ai/info/fine-tune-a-custom-ai-model-without-an-ml-research-team
- Adaption AutoScientist Challenge Terms & Conditions: https://adaptionlabs.ai/autoscientist-challenge
- Live Kaggle ARI v3 variation metadata, inspected 2026-12-20: https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence-v3/PyTorch/ari-v3-full-f32
- ARI v3 Kaggle model page: https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence-v3
