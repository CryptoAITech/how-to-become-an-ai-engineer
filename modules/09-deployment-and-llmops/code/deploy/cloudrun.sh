#!/usr/bin/env bash
# Deploy the API container to Google Cloud Run by hand. Written from the Cloud Run docs (checked 2026-12-05); NOT run.
set -euo pipefail
PROJECT=my-project REGION=us-central1 REPO=apps SERVICE=northwind-api
IMAGE=$REGION-docker.pkg.dev/$PROJECT/$REPO/$SERVICE:v1
gcloud config set project $PROJECT

# One time: turn on the services, create an image repository, store the model key in Secret Manager.
gcloud services enable run.googleapis.com artifactregistry.googleapis.com secretmanager.googleapis.com
gcloud artifacts repositories create $REPO --repository-format=docker --location=$REGION
printf '%s' "$LLM_API_KEY" | gcloud secrets create llm-api-key-prod --data-file=-
NUM=$(gcloud projects describe $PROJECT --format='value(projectNumber)')
gcloud secrets add-iam-policy-binding llm-api-key-prod --role=roles/secretmanager.secretAccessor \
  --member=serviceAccount:$NUM-compute@developer.gserviceaccount.com   # the service's default identity

# Every release: build, push, deploy. Cloud Run prints the public https URL.
gcloud auth configure-docker $REGION-docker.pkg.dev --quiet
docker build -t $IMAGE . && docker push $IMAGE
gcloud run deploy $SERVICE --image=$IMAGE --region=$REGION --allow-unauthenticated \
  --set-env-vars=APP_ENV=prod,LLM_BASE_URL=$LLM_BASE_URL \
  --set-secrets=LLM_API_KEY=llm-api-key-prod:latest \
  --cpu=2 --memory=2Gi --min-instances=0 --max-instances=3
