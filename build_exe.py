"""
Automated build script for Flight Reservation App
This script creates the executable file using PyInstaller
"""

import os
import subprocess
import sys
import shutil

def print_step(message):
    """Print a formatted step message"""
    print("\n" + "="*60)
    print(f"  {message}")
    print("="*60 + "\n")

def check_pyinstaller():
    """Check if PyInstaller is installed"""
    try:
        import PyInstaller
        print("✓ PyInstaller is installed")
        return True
    except ImportError:
        print("✗ PyInstaller is not installed")
        return False

def install_pyinstaller():
    """Install PyInstaller"""
    print_step("Installing PyInstaller")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller==5.10.1"])
        print("✓ PyInstaller installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("✗ Failed to install PyInstaller")
        return False

def create_icon():
    """Create a simple icon file (optional)"""
    print_step("Icon Setup")
    if not os.path.exists("icon.ico"):
        print("⚠ No icon.ico file found")
        print("  You can add a custom icon.ico file to the project directory")
        print("  The build will continue without a custom icon")
        return None
    else:
        print("✓ Found icon.ico")
        return "icon.ico"

def build_executable(icon_path=None):
    """Build the executable using PyInstaller"""
    print_step("Building Executable")
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--onefile",           # Single file executable
        "--windowed",          # No console window
        "--name=FlightReservation",  # Name of the executable
        "--clean",             # Clean cache
    ]
    
    # Add icon if available
    if icon_path:
        cmd.extend(["--icon", icon_path])
    
    # Add the main script
    cmd.append("main.py")
    
    print("Running PyInstaller command:")
    print(" ".join(cmd))
    print()
    
    try:
        subprocess.check_call(cmd)
        print("\n✓ Executable built successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Build failed: {e}")
        return False

def create_distribution_folder():
    """Create a clean distribution folder"""
    print_step("Creating Distribution Package")
    
    dist_folder = "FlightReservation_Package"
    
    # Remove old distribution folder if exists
    if os.path.exists(dist_folder):
        shutil.rmtree(dist_folder)
    
    # Create new distribution folder
    os.makedirs(dist_folder)
    
    # Copy executable
    exe_source = os.path.join("dist", "FlightReservation.exe")
    if os.path.exists(exe_source):
        shutil.copy(exe_source, dist_folder)
        print(f"✓ Copied FlightReservation.exe to {dist_folder}")
    
    # Copy source files
    source_files = [
        "main.py",
        "database.py",
        "home.py",
        "booking.py",
        "reservations.py",
        "edit_reservation.py",
        "requirements.txt",
        "README.md",
        ".gitignore"
    ]
    
    source_folder = os.path.join(dist_folder, "source_code")
    os.makedirs(source_folder)
    
    for file in source_files:
        if os.path.exists(file):
            shutil.copy(file, source_folder)
            print(f"✓ Copied {file} to source_code folder")
    
    # Copy icon if exists
    if os.path.exists("icon.ico"):
        shutil.copy("icon.ico", dist_folder)
        print("✓ Copied icon.ico")
    
    print(f"\n✓ Distribution package created in '{dist_folder}' folder")
    return dist_folder

def cleanup_build_files():
    """Clean up temporary build files"""
    print_step("Cleaning Up Build Files")
    
    folders_to_remove = ["build", "__pycache__"]
    files_to_remove = ["FlightReservation.spec"]
    
    for folder in folders_to_remove:
        if os.path.exists(folder):
            shutil.rmtree(folder)
            print(f"✓ Removed {folder} folder")
    
    for file in files_to_remove:
        if os.path.exists(file):
            os.remove(file)
            print(f"✓ Removed {file}")

def main():
    """Main build process"""
    print("\n" + "="*60)
    print("  FLIGHT RESERVATION APP - BUILD SCRIPT")
    print("="*60)
    
    # Check/Install PyInstaller
    if not check_pyinstaller():
        print("\nPyInstaller is required. Installing now...")
        if not install_pyinstaller():
            print("\nFailed to install PyInstaller. Please install manually:")
            print("  pip install pyinstaller")
            return
    
    # Check for icon
    icon_path = create_icon()
    
    # Build executable
    if not build_executable(icon_path):
        print("\nBuild failed. Please check the errors above.")
        return
    
    # Create distribution package
    dist_folder = create_distribution_folder()
    
    # Cleanup
    cleanup_build_files()
    
    # Final message
    print("\n" + "="*60)
    print("  BUILD COMPLETED SUCCESSFULLY!")
    print("="*60)
    print(f"\n📦 Your distribution package is ready in: {dist_folder}")
    print(f"\n📝 Next steps:")
    print(f"   1. Test the executable: {dist_folder}\\FlightReservation.exe")
    print(f"   2. Upload the source code to GitHub")
    print(f"   3. Create a zip file of '{dist_folder}' for submission")
    print("\n")

if __name__ == "__main__":
    main()
