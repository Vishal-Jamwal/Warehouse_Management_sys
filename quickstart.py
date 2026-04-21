"""
Quick start script for WMS Data Engineering Pipeline.
Run this to verify setup and run a test pipeline execution.
"""

import os
import sys
import subprocess
from pathlib import Path

def print_section(title):
    """Print formatted section header."""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def check_python():
    """Check Python version."""
    print_section("Checking Python Version")
    version = sys.version_info
    print(f"Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ required")
        return False
    
    print("✅ Python version OK")
    return True

def check_dependencies():
    """Check if required packages are installed."""
    print_section("Checking Dependencies")
    
    required = ['mysql', 'yaml', 'pandas']
    missing = []
    
    for package in required:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing.append(package)
    
    if missing:
        print(f"\nInstall missing packages: pip install -r requirements.txt")
        return False
    
    return True

def check_directories():
    """Check if all required directories exist."""
    print_section("Checking Directories")
    
    required_dirs = [
        'config',
        'data/raw',
        'data/processed',
        'data/archive',
        'db',
        'src',
        'logs',
        'pipeline',
        'tests'
    ]
    
    for dir_path in required_dirs:
        full_path = Path(dir_path)
        if full_path.exists():
            print(f"✅ {dir_path}")
        else:
            print(f"❌ {dir_path} - Creating...")
            full_path.mkdir(parents=True, exist_ok=True)
    
    return True

def check_config():
    """Check if config files exist."""
    print_section("Checking Configuration Files")
    
    config_files = [
        'config/config.yaml',
        'config/logging_config.yaml',
        'db/schema.sql',
        '.env.example'
    ]
    
    for config_file in config_files:
        if Path(config_file).exists():
            print(f"✅ {config_file}")
        else:
            print(f"⚠️  {config_file} - Not found")
    
    return True

def generate_sample_data():
    """Generate sample CSV files."""
    print_section("Generating Sample Data")
    
    try:
        os.chdir('tests')
        exec(open('create_sample_data.py').read())
        os.chdir('..')
        return True
    except Exception as e:
        print(f"❌ Failed to generate sample data: {e}")
        return False

def main():
    """Run all checks."""
    print("\n" + "="*60)
    print("  WMS DATA ENGINEERING - QUICK START")
    print("="*60)
    
    checks = [
        ("Python Version", check_python),
        ("Dependencies", check_dependencies),
        ("Directories", check_directories),
        ("Configuration", check_config),
        ("Sample Data", generate_sample_data),
    ]
    
    results = []
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"❌ Error during {check_name}: {e}")
            results.append((check_name, False))
    
    print_section("Setup Summary")
    
    all_passed = True
    for check_name, result in results:
        status = "✅" if result else "❌"
        print(f"{status} {check_name}")
        if not result:
            all_passed = False
    
    print()
    
    if all_passed:
        print("✅ All checks passed! Ready to run pipeline.\n")
        print("Next steps:")
        print("  1. Start MySQL: docker-compose up -d")
        print("  2. Run pipeline: python pipeline/batch_runner.py --stage full")
        print("  3. View logs: tail -f logs/wms_pipeline.log")
        print("  4. Access phpMyAdmin: http://localhost:8080\n")
    else:
        print("❌ Some checks failed. Please resolve issues above.\n")
        return 1
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
