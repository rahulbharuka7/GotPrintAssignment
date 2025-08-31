# Docker Setup Guide for GotPrint AI Assistant

This guide will help you set up and run the GotPrint AI Assistant using Docker.

## 📋 Prerequisites

- Docker installed on your system
- Docker Compose installed
- API keys for OpenAI and/or Google Gemini

## 🚀 Quick Start

### 1. Environment Setup

First, create a `.env` file in the project root with your API keys:

```bash
# Copy the template
cp env_template.txt .env

# Edit the .env file with your actual API keys
```

Example `.env` file:
```env
# OpenAI API Key (Required for image generation)
OPENAI_API_KEY=your_actual_openai_api_key_here

# Google Gemini API Key (Alternative LLM)
GEMINI_API_KEY=your_actual_gemini_api_key_here

# Optional: Set default LLM provider
DEFAULT_LLM_PROVIDER=openai

# Optional: Set temperature for LLM responses (0.0 to 1.0)
DEFAULT_TEMPERATURE=0.7

# Optional: Enable verbose mode
VERBOSE=true
```

### 2. Build and Run

#### Production Mode
```bash
# Build and run the application
docker-compose up --build

# Or run in detached mode
docker-compose up -d --build
```

#### Development Mode
```bash
# Use development configuration
docker-compose -f docker-compose.dev.yml up --build

# Or use the override file (automatically loaded)
docker-compose up --build
```

### 3. Interactive Usage

The application runs in interactive mode. You can:

```bash
# Attach to the running container
docker-compose exec gotprint-ai bash

# Run the application interactively
docker-compose run --rm gotprint-ai python main.py

# Run specific scripts
docker-compose run --rm gotprint-ai python test_image_generation.py
```

## 🛠️ Development Workflow

### Using Development Dockerfile

```bash
# Build development image
docker build -f Dockerfile.dev -t gotprint-ai:dev .

# Run development container
docker run -it --rm \
  -v $(pwd):/app \
  -v $(pwd)/generated_images:/app/generated_images \
  -e OPENAI_API_KEY=your_key \
  -e GEMINI_API_KEY=your_key \
  gotprint-ai:dev
```

### Live Code Development

The development setup mounts your local code into the container, so changes are reflected immediately:

```bash
# Start development environment
docker-compose -f docker-compose.dev.yml up

# Make changes to your code locally
# Changes are immediately available in the container
```

## 📁 Volume Mounts

The Docker setup includes several volume mounts:

- **Source Code**: `./:/app` (development only)
- **Generated Images**: `./generated_images:/app/generated_images`
- **Logs**: `./logs:/app/logs`

## 🔧 Configuration Options

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key for GPT and DALL-E | Required |
| `GEMINI_API_KEY` | Google Gemini API key | Optional |
| `DEFAULT_LLM_PROVIDER` | Preferred LLM provider | `openai` |
| `DEFAULT_TEMPERATURE` | LLM temperature setting | `0.7` |
| `VERBOSE` | Enable verbose output | `true` |

### Ports

- **8000**: Main application port (for future web interface)
- **5678**: Debug port (development only)

## 🐛 Debugging

### View Logs
```bash
# View container logs
docker-compose logs gotprint-ai

# Follow logs in real-time
docker-compose logs -f gotprint-ai
```

### Debug Mode
```bash
# Run with debugger
docker-compose run --rm gotprint-ai python -m debugpy --listen 0.0.0.0:5678 main.py
```

### Shell Access
```bash
# Access container shell
docker-compose exec gotprint-ai bash

# Or run a new container with shell
docker-compose run --rm gotprint-ai bash
```

## 🧹 Cleanup

### Stop and Remove Containers
```bash
# Stop containers
docker-compose down

# Remove containers and networks
docker-compose down --remove-orphans

# Remove everything including volumes
docker-compose down -v
```

### Clean Docker Images
```bash
# Remove unused images
docker image prune

# Remove all unused Docker resources
docker system prune -a
```

## 🔒 Security Considerations

- The container runs as a non-root user (`app`)
- API keys are passed via environment variables
- Source code is mounted read-only in production
- Health checks are configured for monitoring

## 📊 Monitoring

### Health Check
The container includes a health check that verifies Python is working:

```bash
# Check container health
docker-compose ps

# View health check logs
docker inspect gotprint-ai-assistant | grep -A 10 "Health"
```

### Resource Usage
```bash
# Monitor container resources
docker stats gotprint-ai-assistant
```

## 🚨 Troubleshooting

### Common Issues

1. **API Key Errors**
   - Ensure your `.env` file is properly configured
   - Check that API keys are valid and have sufficient credits

2. **Permission Errors**
   - Ensure the `generated_images` directory exists and is writable
   - Run `mkdir -p generated_images logs` if needed

3. **Port Conflicts**
   - Change the port mapping in `docker-compose.yml` if port 8000 is in use
   - Example: `"8001:8000"` to use port 8001 on host

4. **Build Failures**
   - Clear Docker cache: `docker system prune -a`
   - Rebuild without cache: `docker-compose build --no-cache`

### Getting Help

If you encounter issues:

1. Check the logs: `docker-compose logs gotprint-ai`
2. Verify environment variables: `docker-compose exec gotprint-ai env`
3. Test API connectivity from within the container
4. Check Docker and Docker Compose versions

## 📝 Next Steps

- Consider adding a web interface using FastAPI or Flask
- Implement database storage for generated content
- Add monitoring and logging solutions
- Set up CI/CD pipelines for automated testing
