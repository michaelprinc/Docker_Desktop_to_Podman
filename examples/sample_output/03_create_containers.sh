#!/bin/bash
# Skript pro vytvoření Podman kontejnerů
# Vygenerováno: 20241117_120000

# Kontejner: postgres-db
podman run -d --name postgres-db --restart unless-stopped --network webapp-network -p 5432:5432 -v postgres-data:/var/lib/postgresql/data -e "POSTGRES_USER=webapp" -e "POSTGRES_PASSWORD=secret123" -e "POSTGRES_DB=webapp_db" --label "app=webapp" --label "component=database" postgres:13

# Kontejner: redis-cache
podman run -d --name redis-cache --restart unless-stopped --network webapp-network -p 6379:6379 -v redis-data:/data --label "app=webapp" --label "component=cache" redis:alpine

# Kontejner: nginx-web
podman run -d --name nginx-web --restart unless-stopped --network webapp-network -p 80:80 -p 443:443 -v nginx-config:/etc/nginx/conf.d -e "NGINX_HOST=example.com" --label "app=webapp" --label "component=webserver" nginx:latest
