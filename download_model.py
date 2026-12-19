"""
Download the published ARI v2 model files from Hugging Face.

Usage:
    python download_model.py
    python download_model.py --revision main --local-dir ./models/ari-v2

For gated/private repositories, set HF_TOKEN in your environment.
"""

import argparse
import os
from pathlib import Path

from huggingface_hub import snapshot_download

MODEL_ID = "untoldideas/Adaptive-Reasoning-Intelligence-v2"


def main() -> None:
    parser = argparse.ArgumentParser(description="Download Adaptive Reasoning Intelligence v2.")
    parser.add_argument("--revision", default="main", help="Hugging Face branch, tag, or commit.")
    parser.add_argument(
        "--local-dir",
        default="models/Adaptive-Reasoning-Intelligence-v2",
        help="Directory where model files will be saved.",
    )
    args = parser.parse_args()

    destination = Path(args.local_dir).expanduser().resolve()
    destination.mkdir(parents=True, exist_ok=True)

    print(f"Downloading {MODEL_ID} ({args.revision})")
    print(f"Destination: {destination}")
    print("The model files are large. Check available disk space and network usage.")

    snapshot_download(
        repo_id=MODEL_ID,
        revision=args.revision,
        local_dir=str(destination),
        token=os.getenv("HF_TOKEN") or None,
    )

    print(f"Download complete: {destination}")


if __name__ == "__main__":
    main()
