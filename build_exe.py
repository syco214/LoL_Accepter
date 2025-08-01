import subprocess
import sys
import os

def build_executable():
    """
    Build the executable file using PyInstaller.
    """
    print("Building League of Legends Auto Accept executable...")
    print("Clean version with minimal logging")
    
    # PyInstaller command
    cmd = [
        'pyinstaller',
        '--onefile',
        '--console',  # Show console window
        '--name=LeagueAutoAccept',
        '--icon=icon.ico',  # Add your icon here
        'auto_accept.py'
    ]
    
    try:
        # Run PyInstaller
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Executable built successfully!")
            print("📁 Executable location: dist/LeagueAutoAccept.exe")
            print("🚀 You can now run LeagueAutoAccept.exe")
        else:
            print("❌ Failed to build executable")
            print("Error:", result.stderr)
            
    except FileNotFoundError:
        print("❌ PyInstaller not found. Please install it first:")
        print("pip install pyinstaller")
    except Exception as e:
        print(f"❌ Error building executable: {e}")

if __name__ == "__main__":
    build_executable() 