#!/usr/bin/env bash
# Ship Project 5 on the Module 9 setup: Google Cloud Run for the API and the web app, Cloud SQL for Postgres.
# Written from the Cloud Run docs (checked 2026-12-05, see Module 9); NOT run: the course uses no cloud account.
set -euo pipefail
PROJECT=my-project REGION=us-central1 REPO=apps TAG=v1
API=$REGION-docker.pkg.dev/$PROJECT/$REPO/northwind-chat-api:$TAG
WEB=$REGION-docker.pkg.dev/$PROJECT/$REPO/northwind-chat-web:$TAG
gcloud config set project $PROJECT

# One time: a Postgres instance, and the secrets in Secret Manager (never in the image).
gcloud sql instances create northwind-db --database-version=POSTGRES_17 --region=$REGION --tier=db-f1-micro
gcloud sql databases create northwind --instance=northwind-db
printf '%s' "$LLM_API_KEY" | gcloud secrets create llm-api-key --data-file=-
printf '%s' "$DATABASE_URL" | gcloud secrets create database-url --data-file=-

# Every release: build and push both images, deploy the API, then the web app pointed at it.
docker build -f api/Dockerfile -t $API . && docker push $API
gcloud run deploy northwind-chat-api --image=$API --region=$REGION --allow-unauthenticated \
  --add-cloudsql-instances=$PROJECT:$REGION:northwind-db \
  --set-env-vars=OIDC_ISSUER=$OIDC_ISSUER,OIDC_AUDIENCE=northwind-api,LLM_BASE_URL=$LLM_BASE_URL,WEB_ORIGIN=$WEB_ORIGIN \
  --set-secrets=LLM_API_KEY=llm-api-key:latest,DATABASE_URL=database-url:latest \
  --cpu=2 --memory=2Gi --min-instances=0 --max-instances=3
API_URL=$(gcloud run services describe northwind-chat-api --region=$REGION --format='value(status.url)')
docker build -t $WEB --build-arg VITE_API_URL=$API_URL --build-arg VITE_OIDC_ISSUER=$OIDC_ISSUER web && docker push $WEB
gcloud run deploy northwind-chat-web --image=$WEB --region=$REGION --allow-unauthenticated --port=8080
