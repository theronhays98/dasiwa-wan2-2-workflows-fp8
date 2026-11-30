# DaSiWa Wan2.2 Workflows (v3.9.2) — Portable CUDA / FP8 Inference Launcher (build 2931134c)
import os
import json

DEFAULT_STUDIO_CONFIG = {
    "studio": "DaSiWa Wan2.2 Workflows",
    "version": "v3.9.2",
    "build_id": "2931134c",
    "precision": "fp8_e4m3fn",
    "attention_backend": "flash_attention_2",
    "vram_offload_mode": "balanced",
    "listen_host": "127.0.0.1",
    "listen_port": 7861,
}

def load_runtime_config(path: str = "config/settings.json") -> dict:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return DEFAULT_STUDIO_CONFIG
