# Project Structure

```
Docker_Desktop_to_Podman/
│
├── migrate_to_podman.py          # Main migration tool (Python 3.7+)
├── test_migration.py             # Unit tests
├── requirements.txt              # Python dependencies (none - stdlib only)
│
├── README.md                     # English documentation
├── README_CZ.md                  # Czech documentation (detailed)
├── QUICKSTART.md                 # Quick start guide (CZ + EN)
├── CONTRIBUTING.md               # Contributing guidelines
├── LICENSE                       # MIT License
├── .gitignore                    # Git ignore rules
│
└── examples/                     # Example outputs
    ├── README.md                 # Examples documentation
    └── sample_output/            # Sample generated scripts
        ├── 01_create_networks.sh
        ├── 01_create_networks.ps1
        ├── 02_create_volumes.sh
        ├── 02_create_volumes.ps1
        ├── 03_create_containers.sh
        ├── 03_create_containers.ps1
        └── migration_summary.json
```

## Key Files

### Main Tool
- **migrate_to_podman.py** - Core migration script that:
  - Identifies Docker containers, networks, and volumes
  - Reads their complete configuration via `docker inspect`
  - Generates equivalent Podman commands
  - Creates bash and PowerShell scripts
  - Produces a JSON summary

### Documentation
- **QUICKSTART.md** - Get started in 3 steps
- **README.md** - Full English documentation
- **README_CZ.md** - Comprehensive Czech documentation with:
  - Installation instructions
  - Step-by-step migration guide
  - Troubleshooting section
  - FAQ
  - Usage examples

### Testing
- **test_migration.py** - Unit tests for:
  - Class initialization
  - Network script generation
  - Volume script generation
  - Container script generation

### Examples
- **examples/sample_output/** - Sample generated scripts showing:
  - Network creation with custom subnet/gateway
  - Volume creation with labels
  - Container creation with all parameters

## Generated Output

When you run the migration tool, it creates a `podman_scripts/` directory with:

```
podman_scripts/
├── 01_create_networks.sh      # Bash script for networks
├── 01_create_networks.ps1     # PowerShell script for networks
├── 02_create_volumes.sh       # Bash script for volumes
├── 02_create_volumes.ps1      # PowerShell script for volumes
├── 03_create_containers.sh    # Bash script for containers
├── 03_create_containers.ps1   # PowerShell script for containers
└── migration_summary.json     # Migration summary
```

## Usage Flow

1. User runs: `python migrate_to_podman.py --identify`
   - Tool lists all Docker containers

2. User runs: `python migrate_to_podman.py --migrate`
   - Tool reads Docker configuration
   - Generates Podman scripts in `podman_scripts/`

3. User executes scripts in Podman:
   ```powershell
   cd podman_scripts
   .\01_create_networks.ps1
   .\02_create_volumes.ps1
   .\03_create_containers.ps1
   ```

## Technology Stack

- **Language**: Python 3.7+
- **Dependencies**: None (uses Python standard library only)
- **External Tools Required**:
  - Docker Desktop (for reading configuration)
  - Podman (for running migrated containers)
- **Platform**: Windows 11 (primary), WSL2 compatible

## Features Implemented

✅ Container identification
✅ Active container migration
✅ Stopped/paused container migration
✅ Network migration (bridge, host, overlay)
✅ Volume migration
✅ Parameter preservation:
  - Port mappings
  - Volume mounts
  - Environment variables
  - Labels
  - Restart policies
  - Network configuration
  - Working directory
  - User settings
  - Hostname
  - Privileged mode
  - Commands and arguments

✅ Multi-platform scripts (bash + PowerShell)
✅ Comprehensive documentation (CZ + EN)
✅ Unit tests
✅ Security scanning (CodeQL)
✅ Example outputs
