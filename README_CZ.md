# Docker Desktop na Podman - Nástroj pro Migraci

Tento nástroj automatizuje migraci z Docker Desktop na Podman ve Windows 11, včetně všech kontejnerů, sítí a volumes.

**[🚀 Rychlý start](QUICKSTART.md)** | [🇬🇧 English Documentation](README.md) | [🤝 Přispívání](CONTRIBUTING.md)

## 📋 Obsah

- [Funkce](#funkce)
- [Požadavky](#požadavky)
- [Instalace](#instalace)
- [Použití](#použití)
- [Migrace krok za krokem](#migrace-krok-za-krokem)
- [Vygenerované skripty](#vygenerované-skripty)
- [Řešení problémů](#řešení-problémů)
- [Často kladené otázky](#často-kladené-otázky)

## 🎯 Funkce

- ✅ **Identifikace kontejnerů** - Zobrazení všech Docker kontejnerů určených k migraci
- ✅ **Migrace aktivních kontejnerů** - Migrace běžících kontejnerů
- ✅ **Migrace pozastavených kontejnerů** - Migrace zastavených nebo pozastavených kontejnerů
- ✅ **Migrace sítí** - Zachování vlastních Docker sítí včetně konfigurace
- ✅ **Migrace volumes** - Zachování všech Docker volumes a jejich nastavení
- ✅ **Generování skriptů** - Vytvoření Podman-kompatibilních skriptů (.sh a .ps1)
- ✅ **Zachování parametrů** - Zachování port mappingů, proměnných prostředí, volumes, labels a dalších nastavení
- ✅ **Windows 11 kompatibilita** - Optimalizováno pro Windows 11 s PowerShell skripty

## 📦 Požadavky

### Software

1. **Python 3.7 nebo novější**
   - Stáhnout z: https://www.python.org/downloads/
   - Během instalace zaškrtněte "Add Python to PATH"

2. **Docker Desktop** (pro export dat)
   - Musí být nainstalován a běžící během migrace
   - Stáhnout z: https://www.docker.com/products/docker-desktop/

3. **Podman** (cílový systém)
   - Stáhnout z: https://podman.io/getting-started/installation
   - Pro Windows 11: https://github.com/containers/podman/releases

### Systémové požadavky

- **Operační systém**: Windows 11
- **RAM**: Minimálně 4 GB (doporučeno 8 GB+)
- **Diskový prostor**: Závisí na velikosti vašich Docker kontejnerů a volumes

## 🔧 Instalace

### Krok 1: Naklonování nebo stažení nástroje

```powershell
# Pomocí Git
git clone https://github.com/michaelprinc/Docker_Desktop_to_Podman.git
cd Docker_Desktop_to_Podman

# Nebo stáhněte ZIP soubor a rozbalte
```

### Krok 2: Ověření Python instalace

```powershell
python --version
# Mělo by zobrazit: Python 3.7.x nebo vyšší
```

### Krok 3: Instalace Podman (pokud ještě není nainstalován)

1. Stáhněte Podman Desktop z: https://podman-desktop.io/downloads
2. Spusťte instalační program
3. Po instalaci otevřete PowerShell a ověřte instalaci:

```powershell
podman --version
```

## 🚀 Použití

### Základní příkazy

#### 1. Identifikace kontejnerů pro migraci

Tento příkaz zobrazí všechny dostupné Docker kontejnery bez provedení migrace:

```powershell
python migrate_to_podman.py --identify
```

**Výstup:**
```
======================================================================
IDENTIFIKACE DOCKER KONTEJNERŮ PRO MIGRACI
======================================================================

Nalezeno 3 kontejnerů:

1. Název: web-server
   Image: nginx:latest
   Status: running
   ID: a1b2c3d4e5f6

2. Název: database
   Image: postgres:13
   Status: running
   ID: b2c3d4e5f6a1

3. Název: redis-cache
   Image: redis:alpine
   Status: exited
   ID: c3d4e5f6a1b2
```

#### 2. Provedení migrace

Tento příkaz provede kompletní migraci a vygeneruje Podman skripty:

```powershell
python migrate_to_podman.py --migrate
```

#### 3. Migrace s vlastní výstupní složkou

```powershell
python migrate_to_podman.py --migrate --output ./my_podman_scripts
```

#### 4. Pouze generování skriptů (bez spuštění)

```powershell
python migrate_to_podman.py --migrate --dry-run
```

## 📝 Migrace krok za krokem

### Příprava

1. **Ujistěte se, že Docker Desktop běží**
   ```powershell
   docker ps
   # Pokud příkaz funguje, Docker běží správně
   ```

2. **Zastavte kontejnery, které nechcete migrovat** (volitelné)
   ```powershell
   docker stop <container_name>
   docker rm <container_name>
   ```

### Provedení migrace

1. **Spusťte identifikaci** - Zkontrolujte, které kontejnery budou migrovány
   ```powershell
   python migrate_to_podman.py --identify
   ```

2. **Spusťte migraci** - Vygenerujte Podman skripty
   ```powershell
   python migrate_to_podman.py --migrate
   ```

3. **Zkontrolujte vygenerované skripty** - Otevřete složku `podman_scripts`
   ```
   podman_scripts/
   ├── 01_create_networks.sh
   ├── 01_create_networks.ps1
   ├── 02_create_volumes.sh
   ├── 02_create_volumes.ps1
   ├── 03_create_containers.sh
   ├── 03_create_containers.ps1
   └── migration_summary.json
   ```

### Spuštění migrovaných kontejnerů v Podman

#### Pomocí PowerShell (Windows 11)

```powershell
cd podman_scripts

# 1. Vytvořte sítě
.\01_create_networks.ps1

# 2. Vytvořte volumes
.\02_create_volumes.ps1

# 3. Spusťte kontejnery
.\03_create_containers.ps1
```

#### Pomocí Bash (WSL nebo Git Bash)

```bash
cd podman_scripts

# 1. Vytvořte sítě
bash 01_create_networks.sh

# 2. Vytvořte volumes
bash 02_create_volumes.sh

# 3. Spusťte kontejnery
bash 03_create_containers.sh
```

### Ověření migrace

```powershell
# Zkontrolujte běžící kontejnery
podman ps -a

# Zkontrolujte sítě
podman network ls

# Zkontrolujte volumes
podman volume ls

# Zkontrolujte logy konkrétního kontejneru
podman logs <container_name>
```

## 📄 Vygenerované skripty

### 01_create_networks.sh / .ps1

Tento skript vytváří všechny vlastní Docker sítě v Podman:

```bash
podman network create --driver bridge --subnet 172.18.0.0/16 --gateway 172.18.0.1 my-network
```

**Zachovávané parametry:**
- Driver (bridge, host, overlay)
- Subnet a Gateway konfigurace
- Labely

### 02_create_volumes.sh / .ps1

Tento skript vytváří všechny Docker volumes v Podman:

```bash
podman volume create --driver local --label "com.example.version=1.0" my-volume
```

**Zachovávané parametry:**
- Driver
- Labely
- Options (mount options)

### 03_create_containers.sh / .ps1

Tento skript vytváří všechny kontejnery s jejich konfigurací:

```bash
podman run -d --name web-server --restart unless-stopped --network my-network \
  -p 8080:80 -v my-volume:/data -e "ENV_VAR=value" nginx:latest
```

**Zachovávané parametry:**
- Název kontejneru
- Restart policy
- Síťová konfigurace
- Port mappings (hostIP:hostPort:containerPort)
- Volume bindings
- Bind mounts
- Proměnné prostředí
- Labely
- Working directory
- User
- Hostname
- Privileged mode
- Command a argumenty

### migration_summary.json

JSON soubor obsahující souhrn migrace:

```json
{
  "timestamp": "20231117_143000",
  "containers_count": 3,
  "networks_count": 1,
  "volumes_count": 2,
  "containers": [
    {
      "name": "web-server",
      "image": "nginx:latest",
      "status": "running"
    }
  ],
  "networks": ["my-network"],
  "volumes": ["my-volume", "data-volume"]
}
```

## 🔍 Řešení problémů

### Docker není dostupný

**Problém:** `CHYBA: Docker není nainstalován nebo není dostupný.`

**Řešení:**
1. Ujistěte se, že Docker Desktop je nainstalován a spuštěný
2. Otevřete nový PowerShell terminál (po instalaci Dockeru)
3. Ověřte: `docker version`

### Podman není dostupný

**Problém:** `VAROVÁNÍ: Podman není nainstalován nebo není dostupný.`

**Řešení:**
1. Nainstalujte Podman Desktop
2. Restartujte PowerShell
3. Ověřte: `podman version`
4. Nástroj i tak vygeneruje skripty, které můžete spustit později

### Kontejnery se nespustí v Podman

**Problém:** Některé kontejnery nefungují po migraci

**Řešení:**
1. Zkontrolujte logy: `podman logs <container_name>`
2. Ověřte, že všechny images jsou stažené: `podman pull <image_name>`
3. Zkontrolujte, že volumes a sítě byly vytvořeny před kontejnery
4. Některé Docker-specifické funkce nemusí být v Podman podporovány

### Permission denied na volumes

**Problém:** Kontejner nemá přístup k volumes

**Řešení:**
1. Ve Windows 11 může Podman vyžadovat specifická oprávnění
2. Zkuste spustit PowerShell jako Administrátor
3. Zkontrolujte SELinux labely (`:z` nebo `:Z` suffix na volume)

### Síťové problémy

**Problém:** Kontejnery se nemohou navzájem vidět

**Řešení:**
1. Ověřte, že sítě byly vytvořeny: `podman network ls`
2. Zkontrolujte, že kontejnery jsou ve správné síti: `podman inspect <container>`
3. Podman používá jinou síťovou architekturu než Docker Desktop

## ❓ Často kladené otázky

### Mohu migrovat data z volumes?

Ano, ale tento nástroj migruje pouze **definice** volumes, ne jejich obsah. Pro migraci dat:

1. **Export dat z Docker volumes:**
   ```powershell
   docker run --rm -v <volume_name>:/data -v ${PWD}:/backup alpine tar czf /backup/volume-backup.tar.gz -C /data .
   ```

2. **Import dat do Podman volumes:**
   ```powershell
   podman run --rm -v <volume_name>:/data -v ${PWD}:/backup alpine tar xzf /backup/volume-backup.tar.gz -C /data
   ```

### Podporuje nástroj docker-compose?

Aktuálně nástroj nepřevádí docker-compose.yml soubory. Generuje jednotlivé `podman run` příkazy. Pro compose:

1. Podman podporuje `podman-compose` jako alternativu
2. Můžete ručně upravit docker-compose.yml pro použití s podman-compose
3. Nebo použít vygenerované skripty

### Mohu spustit Docker a Podman současně?

Ano, Docker Desktop a Podman mohou běžet souběžně ve Windows 11. Nezasahují si navzájem.

### Co se stane s Docker po migraci?

Nástroj **nemění ani neodstraňuje** nic z Docker. Pouze čte konfiguraci a vytváří Podman ekvivalenty. Docker můžete:
- Ponechat běžící souběžně s Podman
- Odinstalovat po ověření, že Podman funguje správně

### Podporuje nástroj WSL2?

Ano, nástroj funguje s Docker Desktop a Podman v WSL2. Můžete spustit Python skript jak z Windows PowerShell, tak z WSL2 bash.

### Jaké jsou rozdíly mezi Docker a Podman?

Hlavní rozdíly:
- **Podman** nepoužívá daemon - každý kontejner je samostatný proces
- **Podman** podporuje rootless kontejnery lépe
- **Podman** je více kompatibilní s Kubernetes
- Některé Docker-specifické funkce mohou vyžadovat úpravy

### Mohu upravit vygenerované skripty?

Ano! Vygenerované skripty jsou určeny k úpravám. Před spuštěním je můžete zkontrolovat a upravit podle potřeby.

## 📞 Podpora

Pro problémy nebo dotazy:
1. Zkontrolujte sekci [Řešení problémů](#řešení-problémů)
2. Vytvořte issue na GitHub: https://github.com/michaelprinc/Docker_Desktop_to_Podman/issues
3. Zkontrolujte Podman dokumentaci: https://docs.podman.io/

## 📄 Licence

MIT License - viz LICENSE soubor

## 🤝 Přispívání

Příspěvky jsou vítány! Prosím vytvořte pull request nebo issue na GitHub.

---

**Verze:** 1.0.0  
**Autor:** Docker to Podman Migration Tool  
**Datum poslední aktualizace:** Listopad 2024
