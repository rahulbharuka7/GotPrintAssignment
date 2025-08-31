# Makefile for GotPrint AI Assistant Docker Operations

.PHONY: help build run dev clean logs shell test setup

# Default target
help:
	@echo "GotPrint AI Assistant - Docker Operations"
	@echo "=========================================="
	@echo ""
	@echo "Available commands:"
	@echo "  setup     - Initial setup (create .env from template)"
	@echo "  build     - Build production Docker image"
	@echo "  run       - Run production container"
	@echo "  dev       - Run development container"
	@echo "  logs      - View container logs"
	@echo "  shell     - Access container shell"
	@echo "  test      - Run tests in container"
	@echo "  clean     - Clean up containers and images"
	@echo "  stop      - Stop running containers"
	@echo "  restart   - Restart containers"
	@echo ""

# Initial setup
setup:
	@echo "Setting up GotPrint AI Assistant..."
	@if [ ! -f .env ]; then \
		cp env_template.txt .env; \
		echo "Created .env file from template. Please edit it with your API keys."; \
	else \
		echo ".env file already exists."; \
	fi
	@mkdir -p generated_images logs
	@echo "Setup complete!"

# Build production image
build:
	@echo "Building production Docker image..."
	docker-compose build

# Run production container
run:
	@echo "Starting GotPrint AI Assistant in production mode..."
	docker-compose up

# Run development container
dev:
	@echo "Starting GotPrint AI Assistant in development mode..."
	docker-compose -f docker-compose.dev.yml up --build

# View logs
logs:
	@echo "Viewing container logs..."
	docker-compose logs -f gotprint-ai

# Access container shell
shell:
	@echo "Accessing container shell..."
	docker-compose exec gotprint-ai bash

# Run tests
test:
	@echo "Running tests in container..."
	docker-compose run --rm gotprint-ai python -m pytest

# Run image generation test
test-images:
	@echo "Testing image generation..."
	docker-compose run --rm gotprint-ai python test_image_generation.py

# Stop containers
stop:
	@echo "Stopping containers..."
	docker-compose down

# Restart containers
restart:
	@echo "Restarting containers..."
	docker-compose restart

# Clean up everything
clean:
	@echo "Cleaning up Docker resources..."
	docker-compose down --remove-orphans -v
	docker image prune -f
	docker system prune -f

# Full cleanup (including images)
clean-all:
	@echo "Performing full cleanup..."
	docker-compose down --remove-orphans -v
	docker system prune -a -f

# Check container status
status:
	@echo "Container status:"
	docker-compose ps

# Check container health
health:
	@echo "Container health:"
	docker-compose exec gotprint-ai python -c "import sys; print('Python is working!'); sys.exit(0)"

# Build without cache
build-no-cache:
	@echo "Building without cache..."
	docker-compose build --no-cache

# Run in detached mode
run-detached:
	@echo "Starting in detached mode..."
	docker-compose up -d

# Development with live reload
dev-live:
	@echo "Starting development with live reload..."
	docker-compose -f docker-compose.dev.yml up --build

# Debug mode
debug:
	@echo "Starting in debug mode..."
	docker-compose run --rm -p 5678:5678 gotprint-ai python -m debugpy --listen 0.0.0.0:5678 main.py

# Backup generated images
backup-images:
	@echo "Backing up generated images..."
	@if [ -d generated_images ]; then \
		tar -czf generated_images_backup_$(date +%Y%m%d_%H%M%S).tar.gz generated_images/; \
		echo "Backup created: generated_images_backup_$(date +%Y%m%d_%H%M%S).tar.gz"; \
	else \
		echo "No generated_images directory found."; \
	fi

# Show resource usage
resources:
	@echo "Container resource usage:"
	docker stats --no-stream gotprint-ai-assistant

# Validate environment
validate-env:
	@echo "Validating environment configuration..."
	@if [ ! -f .env ]; then \
		echo "ERROR: .env file not found. Run 'make setup' first."; \
		exit 1; \
	fi
	@echo "Environment file exists."
	@if grep -q "your_openai_api_key_here" .env; then \
		echo "WARNING: Please update your API keys in .env file."; \
	fi
