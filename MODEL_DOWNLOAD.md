# Downloading ARI v2

The model weights are hosted on Hugging Face. This repository contains a download script so you can retrieve the exact published files without storing a second copy of the large weights in GitHub.

## Requirements

- Python 3.9 or newer
- Internet connection
- Enough free disk space for the full model snapshot
- Hugging Face access if the model repository requires authentication

Install the dependency:

```powershell
python -m pip install -r requirements.txt
```

Download the model:

```powershell
python download_model.py
```

By default, files are saved to:

```text
models/Adaptive-Reasoning-Intelligence-v2/
```

Choose another destination:

```powershell
python download_model.py --local-dir "D:\\Models\\ARI-v2"
```

For a private or gated model, set your Hugging Face token in the current PowerShell session:

```powershell
$env:HF_TOKEN = "hf_your_token"
python download_model.py
```

Keep your token private. Do not commit it to GitHub.

## Why the weights are not committed to GitHub

The published checkpoint archive was previously recorded at approximately 14.9 GB. GitHub Free includes 10 GiB of Git LFS storage and limits each LFS file to 2 GB. A single full-size checkpoint archive therefore does not fit those limits. See GitHub's current [Git LFS limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage).

The Hugging Face repository remains the canonical location for the model weights. This GitHub repository provides project documentation, experiment notes, and a reproducible download path.
