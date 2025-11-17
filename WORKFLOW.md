# Migration Workflow

This document visualizes the complete migration workflow from Docker Desktop to Podman.

## 🔄 Migration Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           DOCKER DESKTOP                                │
│                                                                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                    │
│  │ Container 1 │  │ Container 2 │  │ Container 3 │  (Active/Paused)   │
│  └─────────────┘  └─────────────┘  └─────────────┘                    │
│                                                                         │
│  ┌─────────────┐  ┌─────────────┐                                     │
│  │  Network 1  │  │  Network 2  │  (Custom networks)                  │
│  └─────────────┘  └─────────────┘                                     │
│                                                                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                    │
│  │  Volume 1   │  │  Volume 2   │  │  Volume 3   │  (Persistent data) │
│  └─────────────┘  └─────────────┘  └─────────────┘                    │
└─────────────────────────────────────────────────────────────────────────┘
                                 │
                                 │ docker inspect (read config)
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                      MIGRATION TOOL (Python)                            │
│                     migrate_to_podman.py                                │
│                                                                         │
│  Step 1: --identify                                                    │
│  ┌───────────────────────────────────────────────────────────┐        │
│  │ • List all containers (active + paused)                   │        │
│  │ • Display: name, image, status, ID                        │        │
│  │ • Show count of containers, networks, volumes             │        │
│  └───────────────────────────────────────────────────────────┘        │
│                                                                         │
│  Step 2: --migrate                                                     │
│  ┌───────────────────────────────────────────────────────────┐        │
│  │ • Read all Docker configurations                          │        │
│  │ • Parse container parameters                              │        │
│  │ • Parse network configurations                            │        │
│  │ • Parse volume settings                                   │        │
│  │ • Generate Podman-compatible commands                     │        │
│  │ • Create bash + PowerShell scripts                        │        │
│  │ • Generate JSON summary                                   │        │
│  └───────────────────────────────────────────────────────────┘        │
└─────────────────────────────────────────────────────────────────────────┘
                                 │
                                 │ Generate scripts
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                        GENERATED SCRIPTS                                │
│                       (podman_scripts/)                                 │
│                                                                         │
│  01_create_networks.sh / .ps1                                          │
│  ┌───────────────────────────────────────────────────────────┐        │
│  │ podman network create --driver bridge --subnet ...        │        │
│  └───────────────────────────────────────────────────────────┘        │
│                                                                         │
│  02_create_volumes.sh / .ps1                                           │
│  ┌───────────────────────────────────────────────────────────┐        │
│  │ podman volume create --driver local --label ...           │        │
│  └───────────────────────────────────────────────────────────┘        │
│                                                                         │
│  03_create_containers.sh / .ps1                                        │
│  ┌───────────────────────────────────────────────────────────┐        │
│  │ podman run -d --name xxx --network xxx -p 8080:80 ...     │        │
│  └───────────────────────────────────────────────────────────┘        │
│                                                                         │
│  migration_summary.json                                                │
│  ┌───────────────────────────────────────────────────────────┐        │
│  │ { "containers": [...], "networks": [...], ... }           │        │
│  └───────────────────────────────────────────────────────────┘        │
└─────────────────────────────────────────────────────────────────────────┘
                                 │
                                 │ Execute scripts
                                 ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                              PODMAN                                     │
│                                                                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                    │
│  │ Container 1 │  │ Container 2 │  │ Container 3 │  (Migrated)        │
│  └─────────────┘  └─────────────┘  └─────────────┘                    │
│                                                                         │
│  ┌─────────────┐  ┌─────────────┐                                     │
│  │  Network 1  │  │  Network 2  │  (Recreated)                        │
│  └─────────────┘  └─────────────┘                                     │
│                                                                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                    │
│  │  Volume 1   │  │  Volume 2   │  │  Volume 3   │  (Recreated)       │
│  └─────────────┘  └─────────────┘  └─────────────┘                    │
└─────────────────────────────────────────────────────────────────────────┘
```

## 📋 Parameter Preservation

The migration tool preserves **ALL** container parameters:

### Container Configuration
- ✅ Name
- ✅ Image and tag
- ✅ Restart policy
- ✅ Status (running → auto-start, stopped → created)

### Network Configuration
- ✅ Network mode (bridge, host, custom)
- ✅ Custom network names
- ✅ Network driver
- ✅ Subnet and gateway
- ✅ Network labels

### Port Mappings
- ✅ Host IP (if specified)
- ✅ Host port
- ✅ Container port
- ✅ Protocol (TCP/UDP)

### Storage
- ✅ Named volumes
- ✅ Bind mounts
- ✅ Mount options
- ✅ Volume drivers
- ✅ Volume labels

### Environment & Runtime
- ✅ Environment variables
- ✅ Working directory
- ✅ User and group
- ✅ Hostname
- ✅ Labels and metadata
- ✅ Privileged mode
- ✅ Command and arguments

## 🎯 Usage Example

### Windows 11 PowerShell

```powershell
# Step 1: Identify what will be migrated
PS> python migrate_to_podman.py --identify

======================================================================
IDENTIFIKACE DOCKER KONTEJNERŮ PRO MIGRACI
======================================================================

Nalezeno 3 kontejnerů:

1. Název: nginx-web
   Image: nginx:latest
   Status: running
   ID: abc123def456

2. Název: postgres-db
   Image: postgres:13
   Status: running
   ID: def456abc123

3. Název: redis-cache
   Image: redis:alpine
   Status: exited
   ID: 789xyz123abc

# Step 2: Generate migration scripts
PS> python migrate_to_podman.py --migrate

======================================================================
MIGRACE Z DOCKER DESKTOP NA PODMAN
======================================================================

✓ Docker je dostupný
✓ Podman je dostupný

Načítání Docker kontejnerů...
✓ Nalezeno 3 kontejnerů
Načítání Docker sítí...
✓ Nalezeno 1 vlastních sítí
Načítání Docker volumes...
✓ Nalezeno 3 volumes

✓ Vygenerovány network skripty
✓ Vygenerovány volume skripty
✓ Vygenerovány container skripty
✓ Vygenerován souhrnný soubor

======================================================================
MIGRACE DOKONČENA
======================================================================

Všechny skripty byly uloženy do složky: podman_scripts

Spusťte skripty v následujícím pořadí:
1. 01_create_networks.ps1
2. 02_create_volumes.ps1
3. 03_create_containers.ps1

# Step 3: Execute migration in Podman
PS> cd podman_scripts
PS> .\01_create_networks.ps1
PS> .\02_create_volumes.ps1
PS> .\03_create_containers.ps1

# Step 4: Verify
PS> podman ps -a
CONTAINER ID  IMAGE           COMMAND  CREATED        STATUS        NAMES
abc123def456  nginx:latest    ...      1 minute ago   Up 1 minute   nginx-web
def456abc123  postgres:13     ...      1 minute ago   Up 1 minute   postgres-db
789xyz123abc  redis:alpine    ...      1 minute ago   Created       redis-cache
```

## 🔍 What Gets Generated

Each script contains commands like:

### Network Script
```bash
podman network create --driver bridge --subnet 172.18.0.0/16 --gateway 172.18.0.1 webapp-network
```

### Volume Script
```bash
podman volume create --driver local --label "app=webapp" postgres-data
```

### Container Script
```bash
podman run -d --name nginx-web --restart unless-stopped \
  --network webapp-network -p 80:80 -p 443:443 \
  -v nginx-config:/etc/nginx/conf.d \
  -e "NGINX_HOST=example.com" \
  --label "app=webapp" \
  nginx:latest
```

## 📊 Migration Summary (JSON)

```json
{
  "timestamp": "20241117_120000",
  "containers_count": 3,
  "networks_count": 1,
  "volumes_count": 3,
  "containers": [
    {
      "name": "nginx-web",
      "image": "nginx:latest",
      "status": "running"
    }
  ],
  "networks": ["webapp-network"],
  "volumes": ["postgres-data", "redis-data", "nginx-config"]
}
```

## ✅ Result

After migration:
- All containers recreated in Podman with identical configuration
- All custom networks recreated with same settings
- All volumes recreated with same configuration
- Ready to run with `podman start <container-name>`
