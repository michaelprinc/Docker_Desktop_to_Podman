#!/usr/bin/env python3
"""
Simple tests for the Docker to Podman migration tool
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from migrate_to_podman import DockerToPodmanMigrator

def test_class_initialization():
    """Test that the migrator class can be initialized"""
    migrator = DockerToPodmanMigrator()
    assert migrator.output_dir.name == "podman_scripts"
    print("✓ Class initialization test passed")

def test_custom_output_dir():
    """Test custom output directory"""
    migrator = DockerToPodmanMigrator(output_dir="custom_dir")
    assert migrator.output_dir.name == "custom_dir"
    print("✓ Custom output directory test passed")

def test_network_script_generation():
    """Test network script generation"""
    migrator = DockerToPodmanMigrator()
    
    # Sample network data
    network = {
        'Name': 'test-network',
        'Driver': 'bridge',
        'IPAM': {
            'Config': [
                {
                    'Subnet': '172.18.0.0/16',
                    'Gateway': '172.18.0.1'
                }
            ]
        },
        'Labels': {
            'app': 'test'
        }
    }
    
    script = migrator.generate_podman_network_script(network)
    assert 'podman network create' in script
    assert 'test-network' in script
    assert '--driver bridge' in script
    assert '--subnet 172.18.0.0/16' in script
    print("✓ Network script generation test passed")

def test_volume_script_generation():
    """Test volume script generation"""
    migrator = DockerToPodmanMigrator()
    
    # Sample volume data
    volume = {
        'Name': 'test-volume',
        'Driver': 'local',
        'Labels': {
            'app': 'test'
        }
    }
    
    script = migrator.generate_podman_volume_script(volume)
    assert 'podman volume create' in script
    assert 'test-volume' in script
    assert '--driver local' in script
    print("✓ Volume script generation test passed")

def test_container_script_generation():
    """Test container script generation"""
    migrator = DockerToPodmanMigrator()
    
    # Sample container data
    container = {
        'Name': '/test-container',
        'Config': {
            'Image': 'nginx:latest',
            'Env': ['ENV_VAR=value'],
            'Labels': {'app': 'test'},
            'WorkingDir': '/app',
            'Hostname': 'test-host'
        },
        'HostConfig': {
            'RestartPolicy': {'Name': 'unless-stopped'},
            'NetworkMode': 'bridge',
            'PortBindings': {
                '80/tcp': [{'HostIp': '', 'HostPort': '8080'}]
            },
            'Binds': []
        },
        'Mounts': []
    }
    
    script = migrator.generate_podman_run_script(container)
    assert 'podman run' in script
    assert '--name test-container' in script
    assert 'nginx:latest' in script
    assert '-p 8080:80/tcp' in script
    assert '--restart unless-stopped' in script
    print("✓ Container script generation test passed")

def run_all_tests():
    """Run all tests"""
    print("=" * 70)
    print("Running Docker to Podman Migration Tool Tests")
    print("=" * 70)
    print()
    
    try:
        test_class_initialization()
        test_custom_output_dir()
        test_network_script_generation()
        test_volume_script_generation()
        test_container_script_generation()
        
        print()
        print("=" * 70)
        print("All tests passed! ✓")
        print("=" * 70)
        return 0
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(run_all_tests())
