# Docker Desktop to Podman Migration Tool

Automated migration tool for migrating from Docker Desktop to Podman on Windows 11, preserving containers, networks, volumes, and all their configurations.

**[🚀 Quick Start Guide](QUICKSTART.md)** | [🇨🇿 Česká dokumentace](README_CZ.md) | [🤝 Contributing](CONTRIBUTING.md)

## 🎯 Features

- ✅ **Container Identification** - List all Docker containers for migration
- ✅ **Active Container Migration** - Migrate running containers
- ✅ **Stopped Container Migration** - Migrate stopped or paused containers
- ✅ **Network Migration** - Preserve custom Docker networks with configuration
- ✅ **Volume Migration** - Preserve all Docker volumes and their settings
- ✅ **Script Generation** - Create Podman-compatible scripts (.sh and .ps1)
- ✅ **Parameter Preservation** - Maintain port mappings, environment variables, volumes, labels, and other settings
- ✅ **Windows 11 Compatibility** - Optimized for Windows 11 with PowerShell scripts

## 📦 Requirements

- **Python 3.7+**
- **Docker Desktop** (for exporting data)
- **Podman** (target system)
- **Windows 11**

## 🚀 Quick Start

```powershell
# 1. Identify containers for migration
python migrate_to_podman.py --identify

# 2. Perform migration and generate scripts
python migrate_to_podman.py --migrate

# 3. Run generated scripts in order
cd podman_scripts
.\01_create_networks.ps1
.\02_create_volumes.ps1
.\03_create_containers.ps1
```

## 📖 Documentation

For detailed documentation in Czech, see [README_CZ.md](README_CZ.md)

### Basic Usage

```powershell
# Identify Docker containers
python migrate_to_podman.py --identify

# Migrate and generate scripts
python migrate_to_podman.py --migrate

# Custom output directory
python migrate_to_podman.py --migrate --output ./my_scripts

# Dry run (generate scripts only)
python migrate_to_podman.py --migrate --dry-run
```

## 📄 Generated Scripts

The tool generates the following scripts:

1. **01_create_networks.sh/.ps1** - Creates Podman networks
2. **02_create_volumes.sh/.ps1** - Creates Podman volumes
3. **03_create_containers.sh/.ps1** - Creates Podman containers
4. **migration_summary.json** - Migration summary in JSON format

## 🔧 What Gets Migrated

### Containers
- Container names
- Images
- Restart policies
- Network configurations
- Port mappings
- Volume mounts
- Environment variables
- Labels
- Working directories
- User settings
- Hostnames
- Privileged mode
- Commands and arguments

### Networks
- Custom networks (bridge, host, overlay)
- Subnets and gateways
- Network labels

### Volumes
- Volume names
- Drivers
- Labels
- Mount options

## 📞 Support

For issues or questions:
1. Check the [troubleshooting section](README_CZ.md#řešení-problémů) in Czech documentation
2. Create an issue on GitHub
3. Check Podman documentation: https://docs.podman.io/

## 📄 License

MIT License

## 🤝 Contributing

Contributions are welcome! Please create a pull request or issue on GitHub.
