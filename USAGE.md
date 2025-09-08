# 🎧 Quick Usage Guide

## Getting Started in 3 Steps

### Step 1: Set Up Your API Key
```bash
# Copy the environment template
cp .env.example .env

# Edit .env and add your ElevenLabs API key
# Replace 'your_elevenlabs_api_key_here' with your actual key
```

### Step 2: Prepare Your Story
Your bedtime story is already in `input/script.txt`! 
To use your own story, simply replace the content of that file.

### Step 3: Generate Your Podcast
```bash
# Option A: Use the easy run script
python run.py

# Option B: Use Docker Compose directly
docker-compose up --build

# Option C: One-liner for quick generation
docker-compose up --build && echo "✅ Done! Check output/ folder"
```

## Your Audio Files
Generated audio files will be in the `output/` directory:
- Single file: `bedtime_story.mp3`
- Multiple files: `bedtime_story_part_01.mp3`, `bedtime_story_part_02.mp3`, etc.

## Common Customizations

### Change Voice Settings
Edit your `.env` file:
```bash
VOICE_ID=alice          # Try: charlie, adam, alice, bill, callum, emily
CHUNK_SIZE=3000         # Larger chunks = fewer files
OUTPUT_FILENAME=my_story # Custom filename
```

### Use Different Story
```bash
# Replace the content in input/script.txt with your story
echo "Your bedtime story here..." > input/script.txt
```

### Debug Mode
```bash
# Enable debug logging
echo "LOG_LEVEL=DEBUG" >> .env
docker-compose up
```

## Troubleshooting Quick Fixes

**"Configuration error: ELEVEN_API_KEY must be set"**
→ Make sure you've edited `.env` with your real API key

**"FileNotFoundError: Input file not found"**
→ Ensure `input/script.txt` exists and has content

**Docker issues**
→ Make sure Docker is running: `docker --version`

**Voice not working**
→ Try different voice: edit `VOICE_ID=charlie` in `.env`

---
**Happy bedtime story generation! 🌙😴**
