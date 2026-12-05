# One cloud: the three big platforms (overview, checked 2026-12-05)

Pick the cloud your company (or target employer) already uses. All three host models from several labs behind one bill and one identity system.

| | Amazon Bedrock (AWS) | Microsoft Foundry (Azure) | Gemini Enterprise Agent Platform (Google Cloud) |
|---|---|---|---|
| Was called | (same name) | Azure AI Studio, then Azure AI Foundry (renamed Nov 2025) | Vertex AI (renamed Apr 2026) |
| Call models with | Converse API: one request shape for every Bedrock model | Azure OpenAI v1 routes / Responses API, plus Foundry Models | Gemini API on `aiplatform.googleapis.com`; Model Garden for partner and open models |
| Run your container | App Runner, ECS/Fargate, Lambda | Container Apps, App Service | Cloud Run, GKE |
| Secrets | Secrets Manager | Key Vault | Secret Manager |
| CI identity without keys | GitHub OIDC -> IAM role | GitHub OIDC -> federated credential (Entra) | GitHub OIDC -> Workload Identity Federation |

The hands-on path in this module is Google Cloud Run (`deploy/cloudrun.sh`, `.github/workflows/deploy.yml`). Both were written from the official docs and were **not run** for the course: no cloud account was created and nothing was deployed publicly.

Sources: Cloud Run docs (gcloud run deploy, secrets, environment variables); google-github-actions/auth v3 and deploy-cloudrun v3 READMEs; Microsoft Learn "What is Microsoft Foundry"; Google Cloud release notes, 22 April 2026; Amazon Bedrock Converse API docs.
