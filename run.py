#!/usr/bin/env python3
"""
Bedtime Podcast Generator - Easy Run Script

This script provides an easy way to run the bedtime podcast generator
without dealing with Docker commands directly.
"""
import os
import sys
import subprocess
from pathlib import Path


def check_requirements():
    """Check if basic requirements are met."""
    errors = []
    
    # Check if Docker is available
    try:
        subprocess.run(['docker', '--version'], 
                      capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        errors.append("Docker is not installed or not available")
    
    # Check if .env file exists
    if not Path('.env').exists():
        errors.append(".env file not found - copy .env.example to .env and add your API key")
    
    # Check if input directory and file exist
    if not Path('input').exists():
        errors.append("input/ directory not found")
    elif not Path('input/script.txt').exists():
        errors.append("input/script.txt not found - place your story text there")
    
    return errors


def run_generator():
    """Run the bedtime podcast generator."""
    print("🌙 Starting Bedtime Podcast Generator...")
    
    # Check requirements
    errors = check_requirements()
    if errors:
        print("❌ Requirements check failed:")
        for error in errors:
            print(f"  - {error}")
        return False
    
    # Ensure output directory exists
    Path('output').mkdir(exist_ok=True)
    
    # Run docker-compose
    try:
        print("🐳 Building and running Docker container...")
        result = subprocess.run([
            'docker-compose', 'up', '--build'
        ], check=True)
        
        print("✅ Generation complete! Check the output/ directory for your audio files.")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Docker command failed: {e}")
        return False
    except KeyboardInterrupt:
        print("\\n🛑 Generation interrupted by user")
        return False


def main():
    """Main function."""
    print("=" * 50)
    print("🎧 BEDTIME PODCAST GENERATOR 🎧")
    print("=" * 50)
    
    success = run_generator()
    
    if success:
        print("\\n🎉 Success! Your bedtime podcast is ready!")
        print("📁 Audio files are in the 'output/' directory")
        print("🌙 Sweet dreams!")
    else:
        print("\\n❌ Generation failed. Please check the error messages above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
