#!/bin/bash

# Bedtime Podcast Generator - Docker Run Script
# Handles all Docker operations with easy commands

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
print_header() {
    echo -e "${BLUE}================================${NC}"
    echo -e "${BLUE}🎧 BEDTIME PODCAST GENERATOR 🎧${NC}"
    echo -e "${BLUE}================================${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ️  $1${NC}"
}

check_requirements() {
    # Check if Docker is running
    if ! docker info >/dev/null 2>&1; then
        print_error "Docker is not running. Please start Docker Desktop."
        exit 1
    fi

    # Check if .env file exists
    if [ ! -f ".env" ]; then
        print_error ".env file not found!"
        echo "Please copy .env.example to .env and add your ElevenLabs API key:"
        echo "cp .env.example .env"
        exit 1
    fi

    # Check if input directory and script exist
    if [ ! -d "input" ]; then
        print_error "input/ directory not found!"
        mkdir -p input
        print_info "Created input/ directory"
    fi

    if [ ! -f "input/script.txt" ]; then
        print_error "input/script.txt not found!"
        echo "Please place your story text in input/script.txt"
        exit 1
    fi

    # Ensure output directory exists
    mkdir -p output
}

show_usage() {
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  run, start          - Build and run the podcast generator (default)"
    echo "  quick              - Quick run without rebuilding"
    echo "  build              - Build the Docker image only"
    echo "  dev                - Run in development mode (interactive shell)"
    echo "  logs               - Show container logs"
    echo "  clean              - Clean up containers and images"
    echo "  status             - Show Docker status and container info"
    echo "  help               - Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0                 # Run the generator"
    echo "  $0 run             # Same as above"
    echo "  $0 dev             # Development mode"
    echo "  $0 clean           # Clean up everything"
}

run_generator() {
    local rebuild=${1:-true}
    
    print_header
    print_info "Starting Bedtime Podcast Generator..."
    
    check_requirements
    
    if [ "$rebuild" = "true" ]; then
        print_info "Building Docker image..."
        docker-compose up --build
    else
        print_info "Running without rebuild..."
        docker-compose up
    fi
    
    if [ $? -eq 0 ]; then
        print_success "Generation complete!"
        print_info "Check the output/ directory for your audio files:"
        ls -la output/ 2>/dev/null || echo "No files generated yet"
    else
        print_error "Generation failed. Check the logs above."
        exit 1
    fi
}

build_only() {
    print_header
    print_info "Building Docker image only..."
    
    check_requirements
    docker-compose build
    
    if [ $? -eq 0 ]; then
        print_success "Build complete!"
    else
        print_error "Build failed."
        exit 1
    fi
}

run_dev_mode() {
    print_header
    print_info "Starting development mode..."
    
    check_requirements
    print_info "You'll get an interactive shell inside the container"
    print_info "Run 'python -m src.main' to test the application"
    
    docker-compose --profile dev run --rm bedtime-podcast-dev /bin/bash
}

show_logs() {
    print_info "Showing container logs..."
    docker-compose logs -f bedtime-podcast || print_error "No logs available"
}

clean_docker() {
    print_header
    print_info "Cleaning up Docker containers and images..."
    
    # Stop and remove containers
    docker-compose down 2>/dev/null || true
    
    # Remove the specific image
    docker rmi bedtime-podcast 2>/dev/null || true
    docker rmi auto-cast-bedtime-podcast 2>/dev/null || true
    
    # Clean up unused images and containers
    docker system prune -f
    
    print_success "Cleanup complete!"
}

show_status() {
    print_header
    print_info "Docker Desktop Status:"
    
    if docker info >/dev/null 2>&1; then
        print_success "Docker is running"
        echo ""
        echo "Docker version:"
        docker --version
        echo ""
        echo "Docker Compose version:"
        docker-compose --version
        echo ""
        echo "Running containers:"
        docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
        echo ""
        echo "Available images:"
        docker images | grep -E "(bedtime|auto-cast)" || echo "No bedtime podcast images found"
    else
        print_error "Docker is not running"
    fi
    
    echo ""
    print_info "Project Status:"
    echo "Environment file: $([ -f .env ] && echo "✅ Found" || echo "❌ Missing")"
    echo "Input file: $([ -f input/script.txt ] && echo "✅ Found" || echo "❌ Missing")"
    echo "Output directory: $([ -d output ] && echo "✅ Ready" || echo "❌ Missing")"
    
    if [ -d output ] && [ "$(ls -A output 2>/dev/null)" ]; then
        echo ""
        echo "Generated audio files:"
        ls -la output/
    fi
}

# Main script logic
case "${1:-run}" in
    "run" | "start" | "")
        run_generator true
        ;;
    "quick")
        run_generator false
        ;;
    "build")
        build_only
        ;;
    "dev" | "development")
        run_dev_mode
        ;;
    "logs")
        show_logs
        ;;
    "clean" | "cleanup")
        clean_docker
        ;;
    "status" | "info")
        show_status
        ;;
    "help" | "--help" | "-h")
        show_usage
        ;;
    *)
        print_error "Unknown command: $1"
        echo ""
        show_usage
        exit 1
        ;;
esac
