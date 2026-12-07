import modal

app = modal.App("frevia-ai-moderation")

image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("libgomp1")
    .pip_install("torch", index_url="https://download.pytorch.org/whl/cpu")
    .pip_install(
        "fastapi>=0.110",
        "uvicorn[standard]>=0.29",
        "pydantic>=2.7",
        "transformers>=4.40",
        "tokenizers>=0.19",
        "sentencepiece>=0.1.99",
        "protobuf>=4.25",
        "safetensors>=0.4",
        "huggingface_hub>=0.23",
        "numpy>=1.24",
        "PyYAML>=6.0",
        "langid>=1.1.6",
    )
    .run_commands(
        "python -c \"from transformers import AutoModel, AutoTokenizer; "
        "AutoTokenizer.from_pretrained('microsoft/mdeberta-v3-base'); "
        "AutoModel.from_pretrained('microsoft/mdeberta-v3-base')\"",
        "python -c \"import shutil, pathlib; from huggingface_hub import snapshot_download; "
        "root = pathlib.Path(snapshot_download('phamkhavy/frevia-moderation-en-stage2')); "
        "en_dst = pathlib.Path('/app/outputs/reports/sensitiveai-en-stage2/run_001/best_model'); "
        "vi_dst = pathlib.Path('/app/outputs/reports/sensitiveai-vi-custom/run_009/best_model'); "
        "en_dst.mkdir(parents=True, exist_ok=True); vi_dst.mkdir(parents=True, exist_ok=True); "
        "[shutil.copy2(p, en_dst / p.name) for p in root.iterdir() if p.is_file()]; "
        "shutil.copytree(root / 'vi_best_model', vi_dst, dirs_exist_ok=True)\"",
    )
    .pip_install("scikit-learn>=1.3", "pandas>=2.0")
    .add_local_file("main.py", remote_path="/app/main.py")
    .add_local_dir("src", remote_path="/app/src", ignore=["**/__pycache__", "**/*.pyc"])
    .add_local_dir("configs", remote_path="/app/configs", ignore=["**/__pycache__", "**/*.pyc"])
    .add_local_file(
        "outputs/reports/sensitiveai-vi-custom/run_pointer.txt",
        remote_path="/app/outputs/reports/sensitiveai-vi-custom/run_pointer.txt",
    )
    .add_local_file(
        "data/processed/lexicon/verified_lexicon.csv",
        remote_path="/app/data/processed/lexicon/verified_lexicon.csv",
    )
    .add_local_file(
        "data/processed/lexicon/verified_lexicon_en_combined.csv",
        remote_path="/app/data/processed/lexicon/verified_lexicon_en_combined.csv",
    )
)


@app.function(
    image=image,
    cpu=2.0,
    memory=6144,
    timeout=120,
    scaledown_window=300,
    min_containers=0,
)
@modal.concurrent(max_inputs=10)
@modal.asgi_app()
def web():
    import os
    import sys

    os.chdir("/app")
    if "/app" not in sys.path:
        sys.path.insert(0, "/app")
    from main import app as fastapi_app

    return fastapi_app
