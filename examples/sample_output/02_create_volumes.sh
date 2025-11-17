#!/bin/bash
# Skript pro vytvoření Podman volumes
# Vygenerováno: 20241117_120000

# Volume pro PostgreSQL data
podman volume create --driver local --label "app=webapp" --label "component=database" postgres-data

# Volume pro Redis data
podman volume create --driver local --label "app=webapp" --label "component=cache" redis-data

# Volume pro Nginx konfigurace
podman volume create --driver local --label "app=webapp" --label "component=webserver" nginx-config
