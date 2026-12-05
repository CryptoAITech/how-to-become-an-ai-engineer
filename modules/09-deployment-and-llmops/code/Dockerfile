# The API container: the Northwind assistant (FastAPI) with its retrieval models baked in.
FROM python:3.13-slim
WORKDIR /srv
ENV PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 HF_HOME=/srv/hf

COPY requirements-app.txt .
RUN pip install --extra-index-url https://download.pytorch.org/whl/cpu -r requirements-app.txt
RUN python -c "from sentence_transformers import SentenceTransformer as S, CrossEncoder as C; \
S('sentence-transformers/all-MiniLM-L6-v2'); C('cross-encoder/ms-marco-MiniLM-L6-v2')"

COPY app/ app/
COPY kb/ kb/
COPY evals/checks.py evals/
RUN useradd --create-home app
USER app
ENV HF_HUB_OFFLINE=1 PORT=8080
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=3s CMD python app/healthcheck.py
CMD exec uvicorn main:app --app-dir app --host 0.0.0.0 --port $PORT --no-access-log
