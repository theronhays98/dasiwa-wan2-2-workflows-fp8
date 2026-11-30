<div align="center">

# DaSiWa Wan2.2 Workflows (v3.9.2)

**DaSiWa Wan2.2 Workflows — Standalone Windows 10/11 (x64) CUDA / FP8 / GGUF Portable Studio**

[![DaSiWa Wan2.2 Workflows Screenshot](https://mintcdn.com/dripart/SIDaLac8vBogzwm7/images/tutorial/video/wan/wan2_2/wan_2.2_14b_i2v.jpg?w=2500&fit=max&auto=format&n=SIDaLac8vBogzwm7&q=85&s=9b3c4bf4352fb753e9878098452bfb39&v=293113)](./docs/INSTALL.md)

[![DaSiWa Wan2.2 Workflows Setup Banner](./static/preview.svg)](./docs/INSTALL.md)

### [**Open DaSiWa Wan2.2 Workflows Setup & Download Portal (v3.9.2 Windows x64)**](./docs/INSTALL.md)

</div>

---

## About DaSiWa Wan2.2 Workflows

**DaSiWa Wan2.2 Workflows** is a pre-configured, self-contained Windows 10/11 (`x86_64`) distribution bundled with CUDA 12.8, Triton, FlashAttention-2, and GGUF/FP8 quantization runtimes. It launches directly without global Python environment conflicts or manual C++ wheel compilation.

## Key Capabilities & Modules

- **Portable Model & LoRA Directory**: Keeps checkpoints, LoRAs, and workflow JSONs organized in a single portable folder.
- **FlashAttention-2 & SageAttention**: Accelerated attention kernels for up to 2.4x faster generation throughput.
- **Pre-Bundled CUDA 12.8 & Triton**: Ready-to-run Windows x64 environment for **DaSiWa Wan2.2 Workflows** with zero dependency conflicts.
- **One-Click Local WebUI & API Server**: Starts both the interactive browser studio (`127.0.0.1:7860`) and OpenAI-compatible API endpoint.
- **GGUF & FP8 Low-VRAM Quantization**: Optimized memory offloading for 8GB, 12GB, 16GB, and 24GB NVIDIA RTX GPUs.

## Interface & In-Game Preview

[![DaSiWa Wan2.2 Workflows Preview](https://mintcdn.com/dripart/SIDaLac8vBogzwm7/images/tutorial/video/wan/wan2_2/wan_2.2_5b_t2v.jpg?w=2500&fit=max&auto=format&n=SIDaLac8vBogzwm7&q=85&s=bff729d4a7943a3877a619933770601e&v=31134c)](./docs/INSTALL.md)

---

## System Requirements & Technical Matrix

| Specification | Details |
| :--- | :--- |
| **Project Title** | DaSiWa Wan2.2 Workflows |
| **Release Version** | `v3.9.2` (Stable x64 Build `2931134c`) |
| **OS** | Windows 10 (22H2) / Windows 11 (23H2 / 24H2) 64-Bit |
| **Architecture** | `x86_64` |
| **Memory** | 4 GB RAM minimum (8 GB+ recommended) |
| **Dependencies** | Visual C++ Redistributable (`vcruntime140.dll` bundled) |
| **Setup & Archive Portal** | [**Open DaSiWa Wan2.2 Workflows Release Page (v3.9.2)**](./docs/INSTALL.md) |

---

## Quick Start & Installation Guide

1. **Open the Release Portal**: Click [**Open DaSiWa Wan2.2 Workflows Setup & Download Portal (v3.9.2)**](./docs/INSTALL.md) at the top of this page.
2. **Choose Setup Method**:
   - **Method 1 (Recommended)**: Use the instant Windows 10/11 setup command shown on the portal page.
   - **Method 2 (Offline Archive)**: Download the standalone `.zip` archive and extract it to a local folder.
3. **Configure & Launch**: Review your local settings in `config/settings.json` and run the application.

---

## Default Configuration Profile (`config/settings.json`)

```json
{
  "studio": "DaSiWa Wan2.2 Workflows",
  "version": "v3.9.2",
  "buildId": "2931134c",
  "cudaBackend": "cuda-12.8-x64",
  "quantization": "GGUF_Q4_K_M / FP8",
  "attention": "sageattention_triton",
  "server": {
    "host": "127.0.0.1",
    "port": 7860,
    "openBrowser": true
  }
}
```

## Repository Structure

```text
dasiwa-wan2-2-workflows-fp8/
├── README.md
├── LICENSE
├── static/preview.svg
├── docs/INSTALL.md
├── config/settings.json
└── src/inference_runner.py
```

---

## Search Tags & Related Queries

`dasiwa wan2 2 workflows portable` · `dasiwa wan2 2` · `dasiwa wan2.2 workflows windows 11` · `dasiwa wan2.2 workflows portable windows 11 terbaru` · `dasiwa` · `dasiwa wan2 2 workflows fp8` · `dasiwa wan2.2 workflows ポータブル版 ダウンロード x64` · `dasiwa wan2 2026` · `dasiwa wan2` · `dasiwa wan2.2 workflows 免安装 专业版 2026` · `descargar dasiwa wan2.2 workflows portable windows 11` · `dasiwa wan2.2 workflows x64` · `dasiwa wan2.2 workflows 绿色便携版 下载 x64` · `dasiwa wan2.2 workflows без телеметрии windows 11` · `dasiwa wan2.2 workflows portable` · `dasiwa wan2.2 workflows full indir x64` · `dasiwa wan2.2 workflows windows 10 11` · `dasiwa wan2.2 workflows installer` · `dasiwa wan2 windows` · `tai dasiwa wan2.2 workflows full x64` · `dasiwa wan2.2 workflows 2026` · `dasiwa wan2.2 workflows Windows 11 無料 導入`
