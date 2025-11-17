# Příklady použití / Usage Examples

Tento adresář obsahuje ukázkové výstupy migračního nástroje.

## Obsah / Contents

- `sample_output/` - Ukázkové vygenerované skripty / Sample generated scripts
- `README.md` - Tento soubor / This file

## Ukázkové scénáře / Sample Scenarios

### Scénář 1: Migrace webové aplikace

Původní Docker setup:
- 1x Nginx kontejner (web server)
- 1x PostgreSQL kontejner (databáze)
- 1x Redis kontejner (cache)
- Vlastní síť pro komunikaci mezi kontejnery
- Persistentní volumes pro data

### Scénář 2: Migrace vývojového prostředí

Původní Docker setup:
- Několik microservices
- Docker Compose konfigurace
- Sdílené volumes
- Port mappings pro debugging

## Jak použít příklady / How to Use Examples

Podívejte se na vygenerované skripty v `sample_output/` pro inspiraci, jak budou vypadat vaše migrační skripty.

See the generated scripts in `sample_output/` for inspiration on what your migration scripts will look like.
