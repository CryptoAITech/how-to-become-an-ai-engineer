# Build the React app once, then serve the static files with nginx (no Node in the final image).
FROM node:24-slim AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY . .
ARG VITE_API_URL=http://localhost:8000
ARG VITE_OIDC_ISSUER=http://localhost:8080/realms/northwind
ARG VITE_OIDC_CLIENT_ID=northwind-web
RUN npm run build

FROM nginx:1.29-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/site /usr/share/nginx/html
EXPOSE 8080
