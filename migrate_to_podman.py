#!/usr/bin/env python3
"""
Docker Desktop to Podman Migration Tool for Windows 11

This script automates the migration of Docker containers, networks, and volumes
from Docker Desktop to Podman, generating Podman-compatible scripts.

Author: Migration Tool
License: MIT
"""

import json
import subprocess
import sys
import os
from typing import List, Dict, Any, Optional
from pathlib import Path
import argparse
from datetime import datetime


class DockerToPodmanMigrator:
    """Main class for migrating Docker Desktop to Podman"""
    
    def __init__(self, output_dir: str = "podman_scripts"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.containers_data = []
        self.networks_data = []
        self.volumes_data = []
        
    def check_docker_installed(self) -> bool:
        """Check if Docker is installed and accessible"""
        try:
            result = subprocess.run(
                ["docker", "version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            return result.returncode == 0
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
    
    def check_podman_installed(self) -> bool:
        """Check if Podman is installed and accessible"""
        try:
            result = subprocess.run(
                ["podman", "version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            return result.returncode == 0
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
    
    def get_docker_containers(self, include_stopped: bool = True) -> List[Dict[str, Any]]:
        """
        Retrieve all Docker containers (running and stopped)
        
        Args:
            include_stopped: Include stopped/paused containers
            
        Returns:
            List of container information dictionaries
        """
        try:
            cmd = ["docker", "ps", "-a", "--format", "{{.ID}}"] if include_stopped else ["docker", "ps", "--format", "{{.ID}}"]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            container_ids = result.stdout.strip().split('\n')
            
            containers = []
            for container_id in container_ids:
                if not container_id:
                    continue
                    
                inspect_result = subprocess.run(
                    ["docker", "inspect", container_id],
                    capture_output=True,
                    text=True,
                    check=True
                )
                container_info = json.loads(inspect_result.stdout)[0]
                containers.append(container_info)
            
            return containers
        except subprocess.CalledProcessError as e:
            print(f"Error getting Docker containers: {e}", file=sys.stderr)
            return []
    
    def get_docker_networks(self) -> List[Dict[str, Any]]:
        """Retrieve all Docker networks"""
        try:
            result = subprocess.run(
                ["docker", "network", "ls", "--format", "{{.ID}}"],
                capture_output=True,
                text=True,
                check=True
            )
            network_ids = result.stdout.strip().split('\n')
            
            networks = []
            for network_id in network_ids:
                if not network_id:
                    continue
                    
                inspect_result = subprocess.run(
                    ["docker", "network", "inspect", network_id],
                    capture_output=True,
                    text=True,
                    check=True
                )
                network_info = json.loads(inspect_result.stdout)[0]
                # Skip default networks
                if network_info['Name'] not in ['bridge', 'host', 'none']:
                    networks.append(network_info)
            
            return networks
        except subprocess.CalledProcessError as e:
            print(f"Error getting Docker networks: {e}", file=sys.stderr)
            return []
    
    def get_docker_volumes(self) -> List[Dict[str, Any]]:
        """Retrieve all Docker volumes"""
        try:
            result = subprocess.run(
                ["docker", "volume", "ls", "--format", "{{.Name}}"],
                capture_output=True,
                text=True,
                check=True
            )
            volume_names = result.stdout.strip().split('\n')
            
            volumes = []
            for volume_name in volume_names:
                if not volume_name:
                    continue
                    
                inspect_result = subprocess.run(
                    ["docker", "volume", "inspect", volume_name],
                    capture_output=True,
                    text=True,
                    check=True
                )
                volume_info = json.loads(inspect_result.stdout)[0]
                volumes.append(volume_info)
            
            return volumes
        except subprocess.CalledProcessError as e:
            print(f"Error getting Docker volumes: {e}", file=sys.stderr)
            return []
    
    def generate_podman_network_script(self, network: Dict[str, Any]) -> str:
        """Generate Podman command to create a network"""
        name = network['Name']
        driver = network.get('Driver', 'bridge')
        
        cmd_parts = [f"podman network create"]
        cmd_parts.append(f"--driver {driver}")
        
        # Add subnet if available
        if 'IPAM' in network and 'Config' in network['IPAM']:
            for config in network['IPAM']['Config']:
                if 'Subnet' in config:
                    cmd_parts.append(f"--subnet {config['Subnet']}")
                if 'Gateway' in config:
                    cmd_parts.append(f"--gateway {config['Gateway']}")
        
        # Add labels
        if 'Labels' in network and network['Labels']:
            for key, value in network['Labels'].items():
                cmd_parts.append(f'--label "{key}={value}"')
        
        cmd_parts.append(name)
        return ' '.join(cmd_parts)
    
    def generate_podman_volume_script(self, volume: Dict[str, Any]) -> str:
        """Generate Podman command to create a volume"""
        name = volume['Name']
        
        cmd_parts = [f"podman volume create"]
        
        # Add driver
        if 'Driver' in volume:
            cmd_parts.append(f"--driver {volume['Driver']}")
        
        # Add labels
        if 'Labels' in volume and volume['Labels']:
            for key, value in volume['Labels'].items():
                cmd_parts.append(f'--label "{key}={value}"')
        
        # Add options
        if 'Options' in volume and volume['Options']:
            for key, value in volume['Options'].items():
                cmd_parts.append(f'--opt "{key}={value}"')
        
        cmd_parts.append(name)
        return ' '.join(cmd_parts)
    
    def generate_podman_run_script(self, container: Dict[str, Any]) -> str:
        """Generate Podman command to run a container"""
        config = container['Config']
        host_config = container['HostConfig']
        name = container['Name'].lstrip('/')
        
        cmd_parts = ["podman run"]
        
        # Add detached mode
        cmd_parts.append("-d")
        
        # Add name
        cmd_parts.append(f"--name {name}")
        
        # Add restart policy
        restart_policy = host_config.get('RestartPolicy', {}).get('Name', 'no')
        if restart_policy and restart_policy != 'no':
            cmd_parts.append(f"--restart {restart_policy}")
        
        # Add network
        network_mode = host_config.get('NetworkMode', 'bridge')
        if network_mode and network_mode != 'default':
            cmd_parts.append(f"--network {network_mode}")
        
        # Add ports
        if 'PortBindings' in host_config and host_config['PortBindings']:
            for container_port, host_bindings in host_config['PortBindings'].items():
                if host_bindings:
                    for binding in host_bindings:
                        host_ip = binding.get('HostIp', '')
                        host_port = binding.get('HostPort', '')
                        if host_ip:
                            cmd_parts.append(f"-p {host_ip}:{host_port}:{container_port}")
                        else:
                            cmd_parts.append(f"-p {host_port}:{container_port}")
        
        # Add volumes/mounts
        if 'Binds' in host_config and host_config['Binds']:
            for bind in host_config['Binds']:
                cmd_parts.append(f"-v {bind}")
        
        # Add Mounts
        if 'Mounts' in container and container['Mounts']:
            for mount in container['Mounts']:
                if mount['Type'] == 'volume':
                    cmd_parts.append(f"-v {mount['Name']}:{mount['Destination']}")
                elif mount['Type'] == 'bind':
                    cmd_parts.append(f"-v {mount['Source']}:{mount['Destination']}")
        
        # Add environment variables
        if 'Env' in config and config['Env']:
            for env in config['Env']:
                cmd_parts.append(f'-e "{env}"')
        
        # Add labels
        if 'Labels' in config and config['Labels']:
            for key, value in config['Labels'].items():
                cmd_parts.append(f'--label "{key}={value}"')
        
        # Add working directory
        if 'WorkingDir' in config and config['WorkingDir']:
            cmd_parts.append(f"--workdir {config['WorkingDir']}")
        
        # Add user
        if 'User' in config and config['User']:
            cmd_parts.append(f"--user {config['User']}")
        
        # Add hostname
        if 'Hostname' in config and config['Hostname']:
            cmd_parts.append(f"--hostname {config['Hostname']}")
        
        # Add privileged mode
        if host_config.get('Privileged', False):
            cmd_parts.append("--privileged")
        
        # Add image
        cmd_parts.append(config['Image'])
        
        # Add command
        if 'Cmd' in config and config['Cmd']:
            cmd_parts.append(' '.join(config['Cmd']))
        
        return ' '.join(cmd_parts)
    
    def identify_containers(self) -> None:
        """Identify and list all Docker containers for migration"""
        print("=" * 70)
        print("IDENTIFIKACE DOCKER KONTEJNERŮ PRO MIGRACI")
        print("=" * 70)
        
        containers = self.get_docker_containers(include_stopped=True)
        
        if not containers:
            print("Nebyly nalezeny žádné kontejnery.")
            return
        
        print(f"\nNalezeno {len(containers)} kontejnerů:\n")
        
        for i, container in enumerate(containers, 1):
            name = container['Name'].lstrip('/')
            image = container['Config']['Image']
            status = container['State']['Status']
            
            print(f"{i}. Název: {name}")
            print(f"   Image: {image}")
            print(f"   Status: {status}")
            print(f"   ID: {container['Id'][:12]}")
            print()
    
    def migrate(self, dry_run: bool = False) -> None:
        """
        Perform the migration from Docker to Podman
        
        Args:
            dry_run: If True, only generate scripts without executing
        """
        print("=" * 70)
        print("MIGRACE Z DOCKER DESKTOP NA PODMAN")
        print("=" * 70)
        print()
        
        # Check prerequisites
        if not self.check_docker_installed():
            print("CHYBA: Docker není nainstalován nebo není dostupný.", file=sys.stderr)
            sys.exit(1)
        
        print("✓ Docker je dostupný")
        
        if not dry_run and not self.check_podman_installed():
            print("VAROVÁNÍ: Podman není nainstalován nebo není dostupný.")
            print("Budou vygenerovány pouze skripty.")
            dry_run = True
        elif not dry_run:
            print("✓ Podman je dostupný")
        
        print()
        
        # Get Docker data
        print("Načítání Docker kontejnerů...")
        self.containers_data = self.get_docker_containers(include_stopped=True)
        print(f"✓ Nalezeno {len(self.containers_data)} kontejnerů")
        
        print("Načítání Docker sítí...")
        self.networks_data = self.get_docker_networks()
        print(f"✓ Nalezeno {len(self.networks_data)} vlastních sítí")
        
        print("Načítání Docker volumes...")
        self.volumes_data = self.get_docker_volumes()
        print(f"✓ Nalezeno {len(self.volumes_data)} volumes")
        
        print()
        
        # Generate scripts
        self._generate_all_scripts()
        
        print()
        print("=" * 70)
        print("MIGRACE DOKONČENA")
        print("=" * 70)
        print(f"\nVšechny skripty byly uloženy do složky: {self.output_dir.absolute()}")
        print("\nSpusťte skripty v následujícím pořadí:")
        print("1. 01_create_networks.sh (nebo .ps1 pro PowerShell)")
        print("2. 02_create_volumes.sh (nebo .ps1 pro PowerShell)")
        print("3. 03_create_containers.sh (nebo .ps1 pro PowerShell)")
        
    def _generate_all_scripts(self) -> None:
        """Generate all Podman migration scripts"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Generate network scripts
        network_script_bash = self.output_dir / "01_create_networks.sh"
        network_script_ps = self.output_dir / "01_create_networks.ps1"
        
        with open(network_script_bash, 'w', encoding='utf-8') as f_bash, \
             open(network_script_ps, 'w', encoding='utf-8') as f_ps:
            
            f_bash.write("#!/bin/bash\n")
            f_bash.write("# Skript pro vytvoření Podman sítí\n")
            f_bash.write(f"# Vygenerováno: {timestamp}\n\n")
            
            f_ps.write("# PowerShell skript pro vytvoření Podman sítí\n")
            f_ps.write(f"# Vygenerováno: {timestamp}\n\n")
            
            if self.networks_data:
                for network in self.networks_data:
                    cmd = self.generate_podman_network_script(network)
                    f_bash.write(f"{cmd}\n")
                    f_ps.write(f"{cmd}\n")
            else:
                f_bash.write("# Žádné vlastní sítě k migraci\n")
                f_ps.write("# Žádné vlastní sítě k migraci\n")
        
        print(f"✓ Vygenerovány network skripty: {network_script_bash.name}, {network_script_ps.name}")
        
        # Generate volume scripts
        volume_script_bash = self.output_dir / "02_create_volumes.sh"
        volume_script_ps = self.output_dir / "02_create_volumes.ps1"
        
        with open(volume_script_bash, 'w', encoding='utf-8') as f_bash, \
             open(volume_script_ps, 'w', encoding='utf-8') as f_ps:
            
            f_bash.write("#!/bin/bash\n")
            f_bash.write("# Skript pro vytvoření Podman volumes\n")
            f_bash.write(f"# Vygenerováno: {timestamp}\n\n")
            
            f_ps.write("# PowerShell skript pro vytvoření Podman volumes\n")
            f_ps.write(f"# Vygenerováno: {timestamp}\n\n")
            
            if self.volumes_data:
                for volume in self.volumes_data:
                    cmd = self.generate_podman_volume_script(volume)
                    f_bash.write(f"{cmd}\n")
                    f_ps.write(f"{cmd}\n")
            else:
                f_bash.write("# Žádné volumes k migraci\n")
                f_ps.write("# Žádné volumes k migraci\n")
        
        print(f"✓ Vygenerovány volume skripty: {volume_script_bash.name}, {volume_script_ps.name}")
        
        # Generate container scripts
        container_script_bash = self.output_dir / "03_create_containers.sh"
        container_script_ps = self.output_dir / "03_create_containers.ps1"
        
        with open(container_script_bash, 'w', encoding='utf-8') as f_bash, \
             open(container_script_ps, 'w', encoding='utf-8') as f_ps:
            
            f_bash.write("#!/bin/bash\n")
            f_bash.write("# Skript pro vytvoření Podman kontejnerů\n")
            f_bash.write(f"# Vygenerováno: {timestamp}\n\n")
            
            f_ps.write("# PowerShell skript pro vytvoření Podman kontejnerů\n")
            f_ps.write(f"# Vygenerováno: {timestamp}\n\n")
            
            if self.containers_data:
                for container in self.containers_data:
                    name = container['Name'].lstrip('/')
                    f_bash.write(f"\n# Kontejner: {name}\n")
                    f_ps.write(f"\n# Kontejner: {name}\n")
                    
                    cmd = self.generate_podman_run_script(container)
                    f_bash.write(f"{cmd}\n")
                    f_ps.write(f"{cmd}\n")
            else:
                f_bash.write("# Žádné kontejnery k migraci\n")
                f_ps.write("# Žádné kontejnery k migraci\n")
        
        print(f"✓ Vygenerovány container skripty: {container_script_bash.name}, {container_script_ps.name}")
        
        # Generate summary JSON
        summary_file = self.output_dir / "migration_summary.json"
        summary = {
            "timestamp": timestamp,
            "containers_count": len(self.containers_data),
            "networks_count": len(self.networks_data),
            "volumes_count": len(self.volumes_data),
            "containers": [
                {
                    "name": c['Name'].lstrip('/'),
                    "image": c['Config']['Image'],
                    "status": c['State']['Status']
                }
                for c in self.containers_data
            ],
            "networks": [n['Name'] for n in self.networks_data],
            "volumes": [v['Name'] for v in self.volumes_data]
        }
        
        with open(summary_file, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        
        print(f"✓ Vygenerován souhrnný soubor: {summary_file.name}")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Docker Desktop to Podman Migration Tool for Windows 11',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Příklady použití:
  %(prog)s --identify          Identifikace Docker kontejnerů
  %(prog)s --migrate           Migrace a generování skriptů
  %(prog)s --output ./scripts  Vlastní výstupní složka
        """
    )
    
    parser.add_argument(
        '--identify',
        action='store_true',
        help='Pouze identifikovat Docker kontejnery bez migrace'
    )
    
    parser.add_argument(
        '--migrate',
        action='store_true',
        help='Provést migraci a vygenerovat Podman skripty'
    )
    
    parser.add_argument(
        '--output',
        type=str,
        default='podman_scripts',
        help='Výstupní složka pro skripty (výchozí: podman_scripts)'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Pouze vygenerovat skripty bez spuštění'
    )
    
    args = parser.parse_args()
    
    # If no action specified, show help
    if not args.identify and not args.migrate:
        parser.print_help()
        sys.exit(0)
    
    migrator = DockerToPodmanMigrator(output_dir=args.output)
    
    if args.identify:
        migrator.identify_containers()
    
    if args.migrate:
        migrator.migrate(dry_run=args.dry_run)


if __name__ == "__main__":
    main()
