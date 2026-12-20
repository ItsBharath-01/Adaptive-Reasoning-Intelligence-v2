# ARI License and Redistribution Review

Review status: PARTIALLY VERIFIED. ARI-specific redistribution clearance remains unresolved.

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

### 2. Adaption / AutoScientist checkpoint rights

Status: Public ownership statement found. Specific contractual terms not verified.

Adaption's public [platform description](https://adaptionlabs.ai/info/what-is-adaption) states that customers own their resulting model weights and can export standard Safetensors checkpoints for deployment elsewhere.

The public statement supports the claim that Adaption presents its service as customer-owned checkpoint generation. However, the specific terms accepted for the account and run that produced ARI, any applicable order or service agreement, and the exact scope of the redistribution grant have not been reviewed.

Checkpoint ownership and permission to redistribute a checkpoint under a particular open-source license are separate questions. Obtain and retain the applicable terms or written confirmation from Adaption before assigning an ARI checkpoint license.

### 3. Kaggle ARI v3 metadata

Status: Metadata observed, legal permission not established.

The Kaggle `ari-v3-full-f32` variation was previously observed displaying Apache 2.0 metadata. A platform metadata field is not independent evidence that the uploader had authority to apply that license to every file in the checkpoint.

Do not treat the Kaggle label as proof of redistribution rights. Confirm the checkpoint's provenance, applicable Adaption terms, upstream notices, and rights for all included materials. Correct the Kaggle license metadata if the rights review does not support it.

### 4. ARI repository source code

Status: No repository-wide license file found during this review.

The GitHub repository did not contain a root `LICENSE` file when checked. Do not add an Apache 2.0 license file until the intended scope is clear and the author has confirmed the license for original repository code.

The license for original source code should be considered separately from the license for model weights.

### 5. Training data and other included materials

Status: Unverified.

The license and redistribution permissions for every dataset, synthetic example, preference pair, evaluation artifact, tokenizer/configuration file, and other third-party material included in a release have not been fully audited.

Do not redistribute training data or other third-party content until its license, consent, and redistribution terms have been checked.

## Release decision

Until the unresolved checks below are completed:

- Do not declare the complete ARI repository or checkpoint as Apache-2.0 licensed.
- Do not add a root Apache 2.0 LICENSE file.
- Do not rely on the Kaggle Apache 2.0 metadata as authorization.
- Do not claim that the full ARI v2 or ARI v3 checkpoint is cleared for redistribution.
- Keep upstream Qwen attribution and license notices with any distribution of Qwen-derived materials, as required by the upstream license.
- Keep source-code licensing, model-weight licensing, and dataset licensing as separate decisions.

## Required evidence to close the review

1. Obtain the exact Adaption terms and conditions accepted for the AutoScientist run that generated the published checkpoint.
2. Obtain written confirmation, if the applicable terms are ambiguous, that the user may publicly redistribute the resulting full checkpoint and identify the permitted license terms.
3. Verify the checkpoint lineage and the exact files included in the Hugging Face and Kaggle releases.
4. Audit the training dataset and any other included third-party materials for redistribution rights.
5. Confirm that required Qwen copyright, license, attribution, and modification notices are preserved.
6. Decide separately whether to license original ARI source code and under which license.
7. Only after these checks, update Hugging Face metadata, Kaggle variation metadata, and repository licensing files consistently.

## Sources reviewed

- Qwen3-4B-Base model page: https://huggingface.co/Qwen/Qwen3-4B-Base
- Qwen3-4B-Base LICENSE: https://huggingface.co/Qwen/Qwen3-4B-Base/blob/main/LICENSE
- Adaption public platform description: https://adaptionlabs.ai/info/what-is-adaption
- ARI v3 Kaggle model page: https://www.kaggle.com/models/itsbharath01/adaptive-reasoning-intelligence-v3
