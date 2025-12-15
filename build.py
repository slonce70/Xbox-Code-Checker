#!/usr/bin/env python3
"""
Build script for creating executable with PyInstaller
"""

import os
import sys
import subprocess
import shutil
import platform

def build_exe():
    """Build the executable using PyInstaller"""
    
    # Clean previous builds
    if os.path.exists('build'):
        shutil.rmtree('build')
    if os.path.exists('dist'):
        shutil.rmtree('dist')
    
    system = platform.system()
    separator = ';' if system == "Windows" else ':'

    # Determine icon path based on OS
    icon_option = ''
    if system == "Windows":
        if os.path.exists('assets/icon.ico'):
            icon_option = '--icon=assets/icon.ico'
    elif system == "Darwin":  # macOS
        if os.path.exists('assets/icon.icns'):
            icon_option = '--icon=assets/icon.icns'
    # Linux typically doesn't use embedded icons in the executable binary in the same way

    # PyInstaller command
    cmd = [
        'pyinstaller',
        '--onefile',
        '--windowed',
        '--name=XboxCodeChecker',
        icon_option,
        '--hidden-import=customtkinter',
        '--hidden-import=PIL',
        '--hidden-import=PIL._tkinter_finder',

        # Add data files (assets)
        f'--add-data=assets{separator}assets' if os.path.exists('assets') else '',

        'main.py'
    ]
    
    # Remove empty arguments
    cmd = [arg for arg in cmd if arg]
    
    print(f"Building for {system}...")
    print(f"Command: {' '.join(cmd)}")

    try:
        subprocess.run(cmd, check=True)
        print("Build completed successfully!")

        ext = ".exe" if system == "Windows" else ""
        print(f"Executable created in dist/XboxCodeChecker{ext}")

    except subprocess.CalledProcessError as e:
        print(f"Build failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    build_exe()