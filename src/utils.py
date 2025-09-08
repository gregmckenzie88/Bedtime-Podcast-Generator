"""
Utility functions for the Bedtime Podcast Generator.
"""
import os
import re
import logging
from typing import List, Optional
from pathlib import Path


logger = logging.getLogger(__name__)


def read_text_file(file_path: str, encoding: str = 'utf-8') -> str:
    """
    Read text content from a file with proper error handling.
    
    Args:
        file_path: Path to the text file
        encoding: File encoding (default: utf-8)
        
    Returns:
        Text content as string
        
    Raises:
        FileNotFoundError: If file doesn't exist
        UnicodeDecodeError: If file can't be decoded with specified encoding
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Input file not found: {file_path}")
    
    try:
        with open(file_path, 'r', encoding=encoding) as file:
            content = file.read().strip()
            
        if not content:
            raise ValueError(f"Input file is empty: {file_path}")
            
        logger.info(f"Successfully read {len(content)} characters from {file_path}")
        return content
        
    except UnicodeDecodeError:
        logger.warning(f"Failed to decode {file_path} with {encoding}, trying latin-1")
        try:
            with open(file_path, 'r', encoding='latin-1') as file:
                content = file.read().strip()
            return content
        except Exception as e:
            raise UnicodeDecodeError(f"Could not decode file {file_path}: {e}")


def chunk_text(text: str, max_chunk_size: int = 2500) -> List[str]:
    """
    Split text into chunks suitable for TTS processing.
    
    Args:
        text: Input text to split
        max_chunk_size: Maximum characters per chunk
        
    Returns:
        List of text chunks
    """
    if len(text) <= max_chunk_size:
        return [text]
    
    # Split by paragraphs first
    paragraphs = text.split('\n\n')
    chunks = []
    current_chunk = ""
    
    for paragraph in paragraphs:
        # If adding this paragraph would exceed chunk size
        if len(current_chunk) + len(paragraph) + 2 > max_chunk_size:
            if current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = paragraph
            else:
                # Paragraph is too long, split by sentences
                sentences = split_by_sentences(paragraph)
                for sentence in sentences:
                    if len(current_chunk) + len(sentence) + 1 > max_chunk_size:
                        if current_chunk:
                            chunks.append(current_chunk.strip())
                            current_chunk = sentence
                        else:
                            # Even single sentence is too long, force split
                            chunks.extend(force_split_text(sentence, max_chunk_size))
                    else:
                        current_chunk += " " + sentence if current_chunk else sentence
        else:
            current_chunk += "\n\n" + paragraph if current_chunk else paragraph
    
    if current_chunk:
        chunks.append(current_chunk.strip())
    
    logger.info(f"Split text into {len(chunks)} chunks")
    return chunks


def split_by_sentences(text: str) -> List[str]:
    """Split text by sentences using regex."""
    # Split on sentence endings, but keep the punctuation
    sentences = re.split(r'([.!?]+)', text)
    result = []
    
    for i in range(0, len(sentences) - 1, 2):
        sentence = sentences[i]
        if i + 1 < len(sentences):
            sentence += sentences[i + 1]
        sentence = sentence.strip()
        if sentence:
            result.append(sentence)
    
    return result


def force_split_text(text: str, max_size: int) -> List[str]:
    """Force split text at word boundaries when chunks are too large."""
    words = text.split()
    chunks = []
    current_chunk = ""
    
    for word in words:
        if len(current_chunk) + len(word) + 1 <= max_size:
            current_chunk += " " + word if current_chunk else word
        else:
            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = word
            else:
                # Single word is too long, split it
                chunks.append(word[:max_size])
                current_chunk = word[max_size:]
    
    if current_chunk:
        chunks.append(current_chunk)
    
    return chunks


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename to be safe for filesystem.
    
    Args:
        filename: Original filename
        
    Returns:
        Sanitized filename
    """
    # Remove or replace invalid characters
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    
    # Remove leading/trailing spaces and dots
    filename = filename.strip(' .')
    
    # Ensure it's not empty
    if not filename:
        filename = "bedtime_story"
    
    return filename


def ensure_directory_exists(directory: str) -> None:
    """Ensure directory exists, create if it doesn't."""
    Path(directory).mkdir(parents=True, exist_ok=True)


def get_output_filepath(output_dir: str, filename: str, extension: str = "mp3") -> str:
    """
    Generate a unique output filepath.
    
    Args:
        output_dir: Output directory
        filename: Base filename
        extension: File extension
        
    Returns:
        Full filepath for output
    """
    ensure_directory_exists(output_dir)
    sanitized_name = sanitize_filename(filename)
    
    base_path = os.path.join(output_dir, f"{sanitized_name}.{extension}")
    
    # If file exists, add a number suffix
    counter = 1
    while os.path.exists(base_path):
        base_path = os.path.join(output_dir, f"{sanitized_name}_{counter}.{extension}")
        counter += 1
    
    return base_path
