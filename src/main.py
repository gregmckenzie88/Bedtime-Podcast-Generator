#!/usr/bin/env python3
"""
Bedtime Podcast Generator - Main Application

Converts text files into soothing bedtime story podcasts using ElevenLabs API.
"""
import os
import sys
import logging
from pathlib import Path
from typing import List

from .config import get_settings, setup_logging
from .utils import read_text_file, chunk_text
from .audio_generator import create_audio_generator


logger = logging.getLogger(__name__)


def main():
    """Main application entry point."""
    try:
        # Load configuration
        settings = get_settings()
        logger = setup_logging(settings.log_level)
        
        logger.info("Starting Bedtime Podcast Generator")
        logger.info(f"Voice: {settings.voice_id}")
        logger.info(f"Output format: {settings.output_format}")
        
        # Determine input file path
        input_file = os.path.join(settings.input_dir, "script.txt")
        
        # Read input text
        logger.info(f"Reading input file: {input_file}")
        text_content = read_text_file(input_file)
        
        logger.info(f"Loaded {len(text_content)} characters of text")
        
        # Split text into manageable chunks
        text_chunks = chunk_text(text_content, settings.chunk_size)
        logger.info(f"Split into {len(text_chunks)} chunks")
        
        # Create audio generator
        audio_generator = create_audio_generator(settings)
        
        # Generate audio files
        logger.info("Starting audio generation...")
        audio_files = audio_generator.generate_audio_from_chunks(
            text_chunks=text_chunks,
            base_filename=settings.output_filename,
            output_dir=settings.output_dir
        )
        
        # Report results
        if audio_files:
            logger.info(f"Successfully generated {len(audio_files)} audio files:")
            for audio_file in audio_files:
                file_size = os.path.getsize(audio_file)
                logger.info(f"  - {os.path.basename(audio_file)} ({file_size:,} bytes)")
            
            print("\\n🎧 Bedtime Podcast Generation Complete! 🎧")
            print(f"Generated {len(audio_files)} audio file(s) in '{settings.output_dir}/':")
            for audio_file in audio_files:
                print(f"  📁 {os.path.basename(audio_file)}")
            
            print(f"\\n🌙 Your soothing bedtime story is ready!")
            print(f"Voice: {settings.voice_id} (British Male)")
            print("Sweet dreams! 😴")
            
        else:
            logger.error("No audio files were generated")
            print("❌ Failed to generate audio files. Check logs for details.")
            sys.exit(1)
            
    except FileNotFoundError as e:
        logger.error(f"File not found: {e}")
        print(f"❌ Error: {e}")
        print("Make sure 'input/script.txt' exists and contains your story text.")
        sys.exit(1)
        
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        print(f"❌ Configuration Error: {e}")
        print("Please check your .env file and ensure all required settings are provided.")
        sys.exit(1)
        
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print(f"❌ Unexpected error: {e}")
        print("Check the logs for more details.")
        sys.exit(1)


def validate_environment():
    """Validate that the environment is properly set up."""
    required_dirs = ["input", "output"]
    
    for dir_name in required_dirs:
        if not os.path.exists(dir_name):
            os.makedirs(dir_name, exist_ok=True)
            print(f"Created directory: {dir_name}/")
    
    input_file = "input/script.txt"
    if not os.path.exists(input_file):
        print(f"⚠️  Warning: {input_file} not found")
        print("Please place your story text in input/script.txt")
        return False
    
    return True


if __name__ == "__main__":
    # Validate environment before running
    if not validate_environment():
        sys.exit(1)
    
    # Run main application
    main()
