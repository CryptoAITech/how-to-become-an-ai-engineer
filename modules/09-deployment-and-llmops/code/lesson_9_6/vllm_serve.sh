#!/usr/bin/env bash
# Serving an open model with vLLM: for a machine with an NVIDIA GPU. From the vLLM docs (checked 2026-12-05); NOT run here.
pip install vllm
vllm serve Qwen/Qwen2.5-1.5B-Instruct --port 8000 --max-model-len 8192 --api-key "$VLLM_API_KEY"

# Or the official container:
docker run --runtime nvidia --gpus all --ipc=host -p 8000:8000 \
  -v ~/.cache/huggingface:/root/.cache/huggingface vllm/vllm-openai:latest --model Qwen/Qwen2.5-1.5B-Instruct

# Then point the app at it: same code, different settings.
# LLM_BASE_URL=http://GPU_HOST:8000/v1 LLM_API=chat MODEL_SMALL=Qwen/Qwen2.5-1.5B-Instruct
