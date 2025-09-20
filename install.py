import os
import subprocess
import sys
import shutil
import platform

# Required npm packages from your Node.js script
npm_packages = [
    "axios"
]

def is_admin():
    """Check if the script is running with administrator privileges."""
    try:
        if platform.system() == "Windows":
            import ctypes
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        else:
            return os.geteuid() == 0
    except:
        return False

def install_npm():
    """Install npm if not installed."""
    try:
        subprocess.run(["npm", "--version"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("[+] npm already installed")
    except:
        print("[-] npm not found. Please install Node.js and npm manually:")
        if platform.system() == "Windows":
            print("   Download from: https://nodejs.org/")
        else:
            print("   Use your package manager: sudo apt install nodejs npm")
        sys.exit(1)

def install_packages():
    """Install npm dependencies."""
    if not os.path.exists("package.json"):
        print("[+] Initializing npm project...")
        subprocess.run(["npm", "init", "-y"], check=True)

    if npm_packages:
        print(f"[+] Installing packages: {', '.join(npm_packages)}")
        subprocess.run(["npm", "install"] + npm_packages, check=True)

def run_gravitus():
    """Run Gravitus."""
    if os.path.exists("gravitus.js"):
        print("[+] Running Gravitus...")
        subprocess.run(["node", "gravitus.js"])
    else:
        print("[-] gravitus.js not found!")
        sys.exit(1)

def self_destruct():
    """Delete this install.py script."""
    file_path = os.path.realpath(__file__)
    print(f"[+] Deleting installer: {file_path}")
    try:
        os.remove(file_path)
    except Exception as e:
        print(f"[-] Could not delete installer: {e}")

if __name__ == "__main__":
    # Check for admin privileges (optional - removed the exit for Windows)
    if not is_admin():
        print("[-] Warning: Not running with administrator privileges")
        print("   Some operations might require elevated permissions")
        # Don't exit on Windows since admin isn't always needed for npm
        if platform.system() != "Windows":
            print("[-] Please run as root (sudo python3 install.py)")
            sys.exit(1)

    install_npm()
    install_packages()
    run_gravitus()
    self_destruct()