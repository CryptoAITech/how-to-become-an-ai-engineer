# The model server container: the course's local stand-in (Qwen2.5-0.5B-Instruct on the CPU).
FROM python:3.13-slim
WORKDIR /srv
ENV PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 HF_HOME=/srv/hf
RUN pip install --extra-index-url https://download.pytorch.org/whl/cpu \
    torch==2.15.0 transformers==5.26.0 fastapi==0.165.1 uvicorn==0.55.0
RUN python -c "from huggingface_hub import snapshot_download as d; d('Qwen/Qwen2.5-0.5B-Instruct')"
COPY server.py .
ENV HF_HUB_OFFLINE=1 HOST=0.0.0.0 PORT=8800 TORCH_THREADS=4
EXPOSE 8800
HEALTHCHECK --interval=10s --timeout=3s CMD python -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8800/health')"
CMD ["python", "server.py"]
