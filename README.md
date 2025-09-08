# 🌙 Bedtime Podcast Generator

A Python application that converts text files into soothing bedtime story podcasts using realistic British male voices through the ElevenLabs API.

## ✨ Features

- 🎙️ **High-Quality Text-to-Speech**: Uses ElevenLabs API with realistic British male voice (Charlie)
- 🐳 **Fully Dockerized**: Easy setup and deployment with Docker
- 📚 **Smart Text Processing**: Automatically chunks long texts for optimal audio generation
- 🎧 **Podcast-Quality Audio**: Generates MP3 files optimized for bedtime listening
- ⚙️ **Configurable**: Customizable voice settings, chunk sizes, and output formats
- 🛡️ **Secure**: Environment variable-based configuration for API keys
- 📊 **Logging**: Comprehensive logging for monitoring and debugging

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose installed
- ElevenLabs API key ([Get one here](https://elevenlabs.io/))

### Setup

1. **Clone or download this project**
   ```bash
   cd auto-cast
   ```

2. **Set up your environment**
   ```bash
   # Copy the example environment file
   cp .env.example .env
   
   # Edit .env and add your ElevenLabs API key
   echo "ELEVEN_API_KEY=your_actual_api_key_here" > .env
   ```

3. **Prepare your story**
   ```bash
   # Your story text should be in input/script.txt
   # (The example story is already there!)
   ```

4. **Generate your bedtime podcast**
   ```bash
   # Build and run the application
   docker-compose up --build
   ```

5. **Find your audio files**
   ```bash
   # Generated audio will be in the output/ directory
   ls -la output/
   ```

## 📁 Project Structure

```
auto-cast/
├── src/                    # Python source code
│   ├── __init__.py        # Package initialization
│   ├── main.py            # Main application entry point
│   ├── audio_generator.py # ElevenLabs API integration
│   ├── config.py          # Configuration management
│   └── utils.py           # Utility functions
├── input/                 # Input text files
│   └── script.txt         # Your story text goes here
├── output/                # Generated audio files
├── requirements.txt       # Python dependencies
├── Dockerfile            # Container configuration
├── docker-compose.yml    # Docker Compose setup
├── .env.example          # Environment configuration template
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## ⚙️ Configuration

The application uses environment variables for configuration. Copy `.env.example` to `.env` and customize:

```bash
# ElevenLabs API Configuration
ELEVEN_API_KEY=your_elevenlabs_api_key_here

# Audio Configuration
VOICE_ID=charlie                    # British male voice
OUTPUT_FORMAT=mp3_44100_128        # High-quality MP3
CHUNK_SIZE=2500                    # Characters per chunk

# Application Settings
LOG_LEVEL=INFO                     # Logging level
OUTPUT_FILENAME=bedtime_story      # Base filename for output
```

### Voice Options

The application defaults to "Charlie" (British male), but you can try other voices:
- `charlie` - British male (recommended for bedtime stories)
- `adam` - American male
- `alice` - British female
- `bill` - American male
- `callum` - American male
- `emily` - American female

## 🐳 Docker Usage

### Standard Usage
```bash
# Build and run once
docker-compose up --build

# Run without rebuilding
docker-compose up
```

### Development Mode
```bash
# Run in development mode with interactive shell
docker-compose --profile dev up bedtime-podcast-dev

# Or run specific commands
docker-compose run --rm bedtime-podcast-dev python -m src.main
```

### Manual Docker Commands
```bash
# Build the image
docker build -t bedtime-podcast .

# Run with volume mounts
docker run --rm \
  --env-file .env \
  -v "$(pwd)/input:/app/input:ro" \
  -v "$(pwd)/output:/app/output:rw" \
  bedtime-podcast
```

## 🔧 Advanced Usage

### Custom Input Files
Place any text file in the `input/` directory and update your configuration:
```bash
# If your file is input/my_story.txt, modify src/main.py or create a custom script
```

### Batch Processing
The application automatically handles long texts by splitting them into chunks. Each chunk becomes a separate audio file.

### Voice Customization
Modify the voice settings in `.env`:
```bash
# Fine-tune voice characteristics (values: 0.0 to 1.0)
STABILITY=0.5          # Voice consistency
SIMILARITY_BOOST=0.5   # Voice similarity to original
STYLE=0.0             # Emotional range
USE_SPEAKER_BOOST=true # Enhance speaker clarity
```

## 📋 Development

### Local Development Setup
```bash
# Install Python dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env with your API key

# Run locally
python -m src.main
```

### Running Tests
```bash
# Run the application with a test file
echo "This is a test story for bedtime." > input/test.txt
python -m src.main
```

## 🛠️ Troubleshooting

### Common Issues

1. **"Configuration error: ELEVEN_API_KEY must be set"**
   - Make sure you've created a `.env` file with your actual API key
   - Verify the API key is valid and has credits

2. **"FileNotFoundError: Input file not found"**
   - Ensure `input/script.txt` exists and contains your story text
   - Check file permissions and path

3. **"Voice 'charlie' validation failed"**
   - Your API key might not have access to this voice
   - Try a different voice ID or check your ElevenLabs account

4. **Docker build failures**
   - Ensure Docker is running and you have internet access
   - Try rebuilding with `docker-compose build --no-cache`

### Logs and Debugging

View detailed logs:
```bash
# Run with debug logging
echo "LOG_LEVEL=DEBUG" >> .env
docker-compose up
```

Check container logs:
```bash
docker-compose logs bedtime-podcast
```

## 📄 License

This project is provided as-is for educational and personal use.

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## 🙏 Acknowledgments

- [ElevenLabs](https://elevenlabs.io/) for providing excellent text-to-speech API
- The Docker community for containerization best practices
- All the bedtime story listeners who inspired this project

---

**Sweet dreams! 🌙😴**
