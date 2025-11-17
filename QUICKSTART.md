# Rychlý start / Quick Start Guide

## 🇨🇿 Česká verze

### Instalace

1. **Stáhněte nástroj**
   ```powershell
   git clone https://github.com/michaelprinc/Docker_Desktop_to_Podman.git
   cd Docker_Desktop_to_Podman
   ```

2. **Ověřte Python**
   ```powershell
   python --version  # Musí být 3.7+
   ```

3. **Nainstalujte Podman** (pokud ještě nemáte)
   - Stáhněte z: https://podman-desktop.io/downloads

### Použití (3 jednoduché kroky)

**Krok 1: Identifikace**
```powershell
python migrate_to_podman.py --identify
```

**Krok 2: Migrace**
```powershell
python migrate_to_podman.py --migrate
```

**Krok 3: Spuštění v Podman**
```powershell
cd podman_scripts
.\01_create_networks.ps1
.\02_create_volumes.ps1
.\03_create_containers.ps1
```

### Ověření

```powershell
podman ps -a        # Zobrazit kontejnery
podman network ls   # Zobrazit sítě
podman volume ls    # Zobrazit volumes
```

---

## 🇬🇧 English Version

### Installation

1. **Download the tool**
   ```powershell
   git clone https://github.com/michaelprinc/Docker_Desktop_to_Podman.git
   cd Docker_Desktop_to_Podman
   ```

2. **Verify Python**
   ```powershell
   python --version  # Must be 3.7+
   ```

3. **Install Podman** (if not already installed)
   - Download from: https://podman-desktop.io/downloads

### Usage (3 simple steps)

**Step 1: Identify**
```powershell
python migrate_to_podman.py --identify
```

**Step 2: Migrate**
```powershell
python migrate_to_podman.py --migrate
```

**Step 3: Run in Podman**
```powershell
cd podman_scripts
.\01_create_networks.ps1
.\02_create_volumes.ps1
.\03_create_containers.ps1
```

### Verification

```powershell
podman ps -a        # List containers
podman network ls   # List networks
podman volume ls    # List volumes
```

---

## 📚 Další dokumentace / More Documentation

- **Úplný průvodce česky:** [README_CZ.md](README_CZ.md)
- **Full English guide:** [README.md](README.md)
- **Příklady / Examples:** [examples/](examples/)

## ❓ Časté otázky / FAQ

**Q: Mohu migrovat pouze některé kontejnery?**  
A: Ano, po vygenerování skriptů můžete ručně odstranit příkazy pro kontejnery, které nechcete migrovat.

**Q: Can I migrate only specific containers?**  
A: Yes, after generating scripts you can manually remove commands for containers you don't want to migrate.

**Q: Co se stane s mými daty?**  
A: Nástroj migruje definice, ne data. Pro migraci dat použijte `docker run` s tar archivem.

**Q: What happens to my data?**  
A: The tool migrates definitions, not data. For data migration use `docker run` with tar archives.

## 🆘 Pomoc / Help

- 🇨🇿 Podrobná dokumentace: [README_CZ.md](README_CZ.md)
- 🇬🇧 Detailed documentation: [README.md](README.md)
- 🐛 Issues: https://github.com/michaelprinc/Docker_Desktop_to_Podman/issues
