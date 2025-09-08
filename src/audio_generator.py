"""
Audio generation using ElevenLabs API for bedtime stories.
"""
import os
import logging
import time
from typing import List, Optional
from pathlib import Path

try:
    from elevenlabs import generate, save, voices
except ImportError:
    raise ImportError(
        "ElevenLabs package not found. Install with: pip install elevenlabs"
    )

from .config import Settings
from .utils import get_output_filepath


logger = logging.getLogger(__name__)


class AudioGenerator:
    """Handles text-to-speech conversion using ElevenLabs API."""
    
    def __init__(self, settings: Settings):
        """
        Initialize the audio generator.
        
        Args:
            settings: Application settings containing API key and voice configuration
        """
        self.settings = settings
        
        # Set API key
        os.environ["ELEVEN_API_KEY"] = settings.eleven_api_key
        
        # Get actual voice ID from available voices
        self.voice_id = self._get_voice_id()
        
        logger.info(f"Initialized AudioGenerator with voice: {self.voice_id}")
    
    def generate_audio_from_text(self, text: str, output_path: str) -> bool:
        """
        Generate audio from text and save to file.
        
        Args:
            text: Text content to convert to speech
            output_path: Path where audio file should be saved
            
        Returns:
            True if successful, False otherwise
        """
        try:
            logger.info(f"Generating audio for {len(text)} characters of text")
            
            # Generate audio using ElevenLabs
            audio = generate(
                text=text,
                voice=self.voice_id,
                model="eleven_multilingual_v2"  # High quality model
            )
            
            # Save audio to file
            save(audio, output_path)
            
            logger.info(f"Successfully generated audio: {output_path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to generate audio: {e}")
            return False
    
    def generate_audio_from_chunks(
        self, 
        text_chunks: List[str], 
        base_filename: str,
        output_dir: str
    ) -> List[str]:
        """
        Generate audio from multiple text chunks.
        
        Args:
            text_chunks: List of text chunks to convert
            base_filename: Base filename for output files
            output_dir: Output directory
            
        Returns:
            List of generated audio file paths
        """
        audio_files = []
        
        for i, chunk in enumerate(text_chunks):
            # Create filename for this chunk
            if len(text_chunks) == 1:
                filename = base_filename
            else:
                filename = f"{base_filename}_part_{i+1:02d}"
            
            output_path = get_output_filepath(output_dir, filename, "mp3")
            
            logger.info(f"Processing chunk {i+1}/{len(text_chunks)}")
            
            success = self.generate_audio_from_text(chunk, output_path)
            
            if success:
                audio_files.append(output_path)
                logger.info(f"Generated: {os.path.basename(output_path)}")
            else:
                logger.error(f"Failed to generate audio for chunk {i+1}")
                continue
            
            # Add small delay to respect API rate limits
            if i < len(text_chunks) - 1:
                time.sleep(1)
        
        return audio_files
    
    def _get_voice_id(self) -> str:
        """
        Get the actual voice ID from ElevenLabs API.
        
        Returns:
            Valid voice ID
        """
        try:
            # Get available voices from ElevenLabs
            available_voices = voices()
            
            # Try to find a voice that matches our preference
            preferred_names = ["charlie", "callum", "adam", "bill"]
            
            for voice in available_voices:
                voice_name = voice.name.lower()
                if any(pref in voice_name for pref in preferred_names):
                    logger.info(f"Found matching voice: {voice.name} (ID: {voice.voice_id})")
                    return voice.voice_id
            
            # If no preferred voice found, use the first available British/English voice
            for voice in available_voices:
                if any(keyword in voice.name.lower() for keyword in ["british", "english", "uk"]):
                    logger.info(f"Using British voice: {voice.name} (ID: {voice.voice_id})")
                    return voice.voice_id
            
            # Fallback to first available voice
            if available_voices:
                first_voice = available_voices[0]
                logger.warning(f"Using fallback voice: {first_voice.name} (ID: {first_voice.voice_id})")
                return first_voice.voice_id
            
        except Exception as e:
            logger.error(f"Could not fetch voices from API: {e}")
        
        # Ultimate fallback - try common voice IDs
        fallback_ids = [
            "pNInz6obpgDQGcFmaJgB",  # Adam (common voice)
            "EXAVITQu4vr4xnSDxMaL",  # Sarah (common voice)
        ]
        
        for voice_id in fallback_ids:
            try:
                # Test if this voice ID works
                test_audio = generate(text="Test", voice=voice_id)
                if test_audio:
                    logger.info(f"Using fallback voice ID: {voice_id}")
                    return voice_id
            except:
                continue
        
        # Final fallback
        logger.error("Could not find any working voice, using default")
        return "pNInz6obpgDQGcFmaJgB"
    
    def validate_voice(self) -> bool:
        """
        Validate that the specified voice is available.
        
        Returns:
            True if voice is valid, False otherwise
        """
        try:
            # Try to generate a very short sample to validate voice
            test_audio = generate(
                text="Test",
                voice=self.voice_id
            )
            
            if test_audio:
                logger.info(f"Voice '{self.voice_id}' validated successfully")
                return True
            else:
                logger.error(f"Voice '{self.voice_id}' validation failed")
                return False
                
        except Exception as e:
            logger.error(f"Voice validation error: {e}")
            return False
    
    def get_available_voices(self) -> List[str]:
        """
        Get list of available voices.
        
        Returns:
            List of available voice names and IDs
        """
        try:
            logger.info("Fetching available voices...")
            available_voices = voices()
            voice_list = []
            
            for voice in available_voices:
                voice_list.append(f"{voice.name} ({voice.voice_id})")
            
            return voice_list
        except Exception as e:
            logger.error(f"Could not fetch available voices: {e}")
            return ["Unable to fetch voices"]


def create_audio_generator(settings: Settings) -> AudioGenerator:
    """
    Factory function to create an AudioGenerator instance.
    
    Args:
        settings: Application settings
        
    Returns:
        Configured AudioGenerator instance
    """
    generator = AudioGenerator(settings)
    
    # Validate voice before returning
    if not generator.validate_voice():
        logger.warning(f"Voice '{settings.voice_id}' may not be available")
        available_voices = generator.get_available_voices()
        if available_voices:
            logger.info(f"Available voices: {', '.join(available_voices)}")
    
    return generator
