#!/bin/bash
# Skript pro vytvoření Podman sítí
# Vygenerováno: 20241117_120000

# Vytvoření vlastní bridge sítě pro webovou aplikaci
podman network create --driver bridge --subnet 172.18.0.0/16 --gateway 172.18.0.1 webapp-network
