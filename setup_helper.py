#!/usr/bin/env python3
"""
Setup and Configuration Helper
Helps users set up and configure the Domain Reputation System
"""

import os
import sys
from pathlib import Path


def print_header(text: str):
    """Print formatted header"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)


def print_section(text: str):
    """Print formatted section"""
    print(f"\n→ {text}")
    print("-" * 70)


def check_python_version():
    """Check if Python version is compatible"""
    print_section("Checking Python Version")

    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")

    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Error: Python 3.8+ required")
        return False

    print("✅ Python version is compatible")
    return True


def check_dependencies():
    """Check if required packages are installed"""
    print_section("Checking Dependencies")

    required_packages = [
        "groq",
        "pydantic",
        "dotenv",
        "requests",
    ]

    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - NOT INSTALLED")
            missing.append(package)

    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("\nTo install, run:")
        print(f"  pip install {' '.join(missing)}")
        return False

    print("\n✅ All dependencies installed")
    return True


def check_environment_file():
    """Check if .env file exists and is configured"""
    print_section("Checking Environment Configuration")

    env_file = Path(".env")
    env_example = Path(".env.example")

    if not env_file.exists():
        print("❌ .env file not found")
        if env_example.exists():
            print("\n✓ .env.example found. Creating .env from template...")
            env_file.write_text(env_example.read_text())
            print("✅ .env file created from template")
        else:
            print("\n⚠️  Creating minimal .env file...")
            env_file.write_text("GROQ_API_KEY=your_api_key_here\n")
            print("⚠️  .env created but API key is not configured")
            return False
    else:
        print("✅ .env file exists")

    # Check if API key is configured
    env_content = env_file.read_text()
    if "your_api_key_here" in env_content or "GROQ_API_KEY=" not in env_content:
        print("⚠️  API key is not configured")
        print("\nTo configure:")
        print("1. Get your API key from https://console.groq.com/keys")
        print("2. Edit .env file and set GROQ_API_KEY=your_actual_key")
        return False

    print("✅ API key is configured")
    return True


def check_project_structure():
    """Check if all project files exist"""
    print_section("Checking Project Structure")

    required_files = [
        "domain_reputation_model.py",
        "email_system.py",
        "api_wrapper.py",
        "config.py",
        "main.py",
        "examples.py",
        "test_reputation_system.py",
        "requirements.txt",
        "README.md",
        "QUICKSTART.md",
    ]

    missing = []
    for file in required_files:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
            missing.append(file)

    if missing:
        print(f"\n❌ Missing files: {', '.join(missing)}")
        return False

    print("\n✅ All project files present")
    return True


def test_groq_connection():
    """Test connection to Groq API"""
    print_section("Testing Groq API Connection")

    try:
        from groq import Groq
        from dotenv import load_dotenv

        load_dotenv()
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key or api_key == "your_api_key_here":
            print("⚠️  API key not configured. Skipping connection test.")
            return False

        print("Initializing Groq client...")
        client = Groq(api_key=api_key)

        print("Testing simple API call...")
        message = client.chat.completions.create(
            messages=[{"role": "user", "content": "Say 'OK'"}],
            model="mixtral-8x7b-32768",
            max_tokens=10,
        )

        print("✅ Groq API connection successful")
        return True

    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False


def test_imports():
    """Test if all imports work"""
    print_section("Testing Imports")

    imports = [
        ("domain_reputation_model", "GroqDomainReputationModel"),
        ("email_system", "EmailReputationSystem"),
        ("api_wrapper", "DomainReputationAPI"),
    ]

    for module, cls in imports:
        try:
            exec(f"from {module} import {cls}")
            print(f"✅ from {module} import {cls}")
        except Exception as e:
            print(f"❌ from {module} import {cls}")
            print(f"   Error: {e}")
            return False

    print("\n✅ All imports successful")
    return True


def run_diagnostics():
    """Run all diagnostic checks"""
    print_header("Domain Reputation System - Diagnostics")

    checks = [
        ("Python Version", check_python_version),
        ("Project Files", check_project_structure),
        ("Dependencies", check_dependencies),
        ("Environment Configuration", check_environment_file),
        ("Module Imports", test_imports),
        ("Groq API Connection", test_groq_connection),
    ]

    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ Error during check: {e}")
            results.append((name, False))

    # Summary
    print_header("Diagnostic Summary")

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {name}")

    print(f"\nTotal: {passed}/{total} checks passed")

    if passed == total:
        print("\n🎉 All checks passed! System is ready to use.")
        return True
    else:
        print("\n⚠️  Please fix the issues above and try again.")
        return False


def show_next_steps():
    """Show next steps for user"""
    print_header("Next Steps")

    print("""
1. VERIFY SETUP
   python setup_helper.py

2. RUN EXAMPLES
   python main.py
   python examples.py

3. RUN TESTS
   python test_reputation_system.py

4. READ DOCUMENTATION
   - README.md: Complete guide
   - QUICKSTART.md: Quick setup
   - INTEGRATION_GUIDE.md: Integration patterns

5. INTEGRATE WITH YOUR SYSTEM
   - Use DomainReputationAPI for simplest integration
   - See INTEGRATION_GUIDE.md for examples
   - Check examples.py for 10+ practical examples

6. GET GROQ API KEY (if not done yet)
   - Visit https://console.groq.com/keys
   - Create account and generate key
   - Add to .env file

Questions? Check:
- README.md (full documentation)
- QUICKSTART.md (5-minute setup)
- INTEGRATION_GUIDE.md (integration examples)
""")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Setup and configuration helper for Domain Reputation System"
    )
    parser.add_argument(
        "--full", action="store_true", help="Run full diagnostics"
    )
    parser.add_argument(
        "--quick", action="store_true", help="Quick setup check"
    )
    parser.add_argument(
        "--test-api", action="store_true", help="Test Groq API connection only"
    )

    args = parser.parse_args()

    if args.test_api:
        test_groq_connection()
    elif args.quick:
        print_header("Quick Setup Check")
        check_python_version()
        check_project_structure()
        check_environment_file()
    elif args.full or not any([args.full, args.quick, args.test_api]):
        # Default: run full diagnostics
        success = run_diagnostics()
        show_next_steps()
        sys.exit(0 if success else 1)
