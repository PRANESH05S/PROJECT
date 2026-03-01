#!/usr/bin/env python3
"""
Smart Pest Detection System - Requirements Verification
Checks if all dependencies are installed and accessible
"""

import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    print("🔍 Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor} (Need 3.8+)")
        return False

def check_package(package_name, import_name=None):
    """Check if a package is installed"""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        print(f"   ✅ {package_name}")
        return True
    except ImportError:
        print(f"   ❌ {package_name} (not installed)")
        return False

def check_packages():
    """Check all required packages"""
    print("\n📦 Checking dependencies...")
    
    packages = [
        ('torch', 'torch'),
        ('torchvision', 'torchvision'),
        ('Flask', 'flask'),
        ('Pillow', 'PIL'),
        ('numpy', 'numpy'),
        ('matplotlib', 'matplotlib'),
        ('seaborn', 'seaborn'),
        ('pandas', 'pandas'),
        ('PySpark', 'pyspark'),
        ('google-generativeai', 'google.generativeai'),
    ]
    
    results = []
    for package, import_name in packages:
        results.append(check_package(package, import_name))
    
    return all(results)

def check_model_file():
    """Check if model file exists"""
    print("\n📁 Checking model file...")
    model_path = Path('model_epoch_9.pth')
    if model_path.exists():
        size_mb = model_path.stat().st_size / (1024 * 1024)
        print(f"   ✅ model_epoch_9.pth ({size_mb:.2f} MB)")
        return True
    else:
        print(f"   ⚠️  model_epoch_9.pth not found")
        print(f"      Please place your PyTorch model in the project root")
        return False

def check_env_file():
    """Check if .env file exists"""
    print("\n⚙️  Checking configuration...")
    env_path = Path('.env')
    if env_path.exists():
        print("   ✅ .env file exists")
        # Check if API key is set
        try:
            with open('.env', 'r') as f:
                content = f.read()
                if 'GOOGLE_API_KEY=' in content:
                    if 'your_google_api_key_here' in content:
                        print("   ⚠️  GOOGLE_API_KEY not configured")
                        return False
                    else:
                        print("   ✅ GOOGLE_API_KEY configured")
                        return True
                else:
                    print("   ⚠️  GOOGLE_API_KEY not found in .env")
                    return False
        except Exception as e:
            print(f"   ❌ Error reading .env: {e}")
            return False
    else:
        print("   ⚠️  .env file not found")
        print("      Run: copy .env.example .env (Windows)")
        print("      Or:  cp .env.example .env (Mac/Linux)")
        return False

def check_directories():
    """Check required directories"""
    print("\n📂 Checking directories...")
    
    dirs = ['templates', 'static', 'uploads']
    results = []
    
    for dir_name in dirs:
        dir_path = Path(dir_name)
        if dir_path.exists():
            print(f"   ✅ {dir_name}/")
            results.append(True)
        else:
            print(f"   ❌ {dir_name}/ (missing)")
            results.append(False)
    
    return all(results)

def check_torch_device():
    """Check PyTorch device availability"""
    print("\n🔧 Checking PyTorch setup...")
    try:
        import torch
        device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"   ✅ Device: {device.upper()}")
        if device == "cuda":
            print(f"   ✅ CUDA Version: {torch.version.cuda}")
            print(f"   ✅ GPU: {torch.cuda.get_device_name(0)}")
        return True
    except Exception as e:
        print(f"   ⚠️  Error checking device: {e}")
        return False

def main():
    """Run all checks"""
    print("\n" + "="*50)
    print("  SMART PEST DETECTION SYSTEM")
    print("  Requirements Verification")
    print("="*50 + "\n")
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_packages),
        ("Model File", check_model_file),
        ("Configuration", check_env_file),
        ("Directories", check_directories),
        ("PyTorch Setup", check_torch_device),
    ]
    
    results = []
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"\n❌ Error in {check_name}: {e}")
            results.append((check_name, False))
    
    # Summary
    print("\n" + "="*50)
    print("  VERIFICATION SUMMARY")
    print("="*50)
    
    for check_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {check_name}")
    
    all_passed = all(result for _, result in results)
    
    if all_passed:
        print("\n🎉 All checks passed! System is ready to run.")
        print("\nTo start: python app.py")
        return 0
    else:
        print("\n⚠️  Some checks failed. Please resolve issues above.")
        print("\nCommon fixes:")
        print("1. Run: pip install -r requirements.txt")
        print("2. Place model_epoch_9.pth in project root")
        print("3. Create .env from .env.example and add API key")
        print("4. Ensure directories exist: templates/, static/, uploads/")
        return 1

if __name__ == '__main__':
    sys.exit(main())
