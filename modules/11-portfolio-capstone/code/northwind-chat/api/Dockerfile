# The API container: FastAPI + the Module 5 assistant, with its search models baked in.
# Build from the repo root: docker build -f api/Dockerfile -t northwind-chat-api .
FROM python:3.13-slim
WORKDIR /srv
ENV PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 HF_HOME=/srv/hf

COPY api/requirements-app.txt .
RUN pip install --extra-index-url https://download.pytorch.org/whl/cpu -r requirements-app.txt
RUN python -c "from sentence_transformers import SentenceTransformer as S, CrossEncoder as C; \
S('sentence-transformers/all-MiniLM-L6-v2'); C('cross-encoder/ms-marco-MiniLM-L6-v2')"
COPY api/requirements-extra.txt .
RUN pip install -r requirements-extra.txt

COPY api/app/ app/
COPY kb/ kb/
RUN useradd --create-home app
USER app
ENV HF_HUB_OFFLINE=1 KB_DIR=/srv/kb PORT=8000
EXPOSE 8000
HEALTHCHECK --interval=10s --timeout=3s CMD python -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/health')"
CMD exec uvicorn app.main:create_app --factory --host 0.0.0.0 --port $PORT --no-access-log
