#!/usr/bin/env python3
"""
Standalone launcher for Music Theory Engine.

This script launches the GUI application.
"""

import sys

def main():
    """Launch Music Theory Engine."""
    try:
        from music_engine.main_gui import main
        main()
    except ImportError as e:
        print(f"Import error: {e}")
        print("Trying alternative import...")

        # Alternative: run as module
        try:
            import subprocess
            subprocess.run([sys.executable, "-m", "music_engine.main_gui"])
        except Exception as e2:
            print(f"Failed to launch: {e2}")
            sys.exit(1)
