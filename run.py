#!/usr/bin/env python3
"""
Helper script to run either the desktop or web version of the Image Measurement Tool.
"""

import sys
import os

def show_menu():
    print("\n" + "="*60)
    print("  Image Measurement Tool - Version Selector")
    print("="*60)
    print("\nChoose which version to run:\n")
    print("  1. Desktop Version (Tkinter GUI)")
    print("  2. Web Version (Flask Web App)")
    print("  3. Exit")
    print("\n" + "="*60)

def run_desktop():
    print("\n🚀 Starting Desktop Version...\n")
    os.system("python image_measure.py")

def run_web():
    print("\n🌐 Starting Web Version...")
    print("📍 Open your browser and go to: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the server\n")
    os.system("python web_measure.py")

def main():
    while True:
        show_menu()
        
        try:
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == '1':
                run_desktop()
            elif choice == '2':
                run_web()
            elif choice == '3':
                print("\n👋 Goodbye!\n")
                sys.exit(0)
            else:
                print("\n❌ Invalid choice. Please enter 1, 2, or 3.")
                input("Press Enter to continue...")
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!\n")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ Error: {e}")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()

