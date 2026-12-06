# Module 11 — Portfolio Capstone

A small help-center chat app (Northwind Chat) with auth, citations, and evals, plus a portfolio README you can adapt. Sample users and data are invented.

## In this folder

- `quiz.md` — quiz for this module
- `exercises.md` — practice exercises
- `code/` — lesson code, recorded outputs, and a detailed `code/README.md`

## Video

Watch the video: https://youtu.be/6faLMxvBtVo

## How to run it

In `code/`, create a virtual environment and `pip install -r requirements.txt`. Copy `code/northwind-chat/.env.example` and `code/northwind-chat/web/.env.example` to `.env` in those folders. The web app needs Node.js and npm. Docker is used for Keycloak. Full-stack `docker compose up` was not run; services were started as local processes. See `code/README.md`.
