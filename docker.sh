#!/usr/bin/env bash
# RAG QA Chatbot - Docker Helper Script
# Usage: ./docker.sh {up|down|logs|clean}

set -e

PROJECT_NAME="rag-qa-chatbot"
COMPOSE_FILE="docker-compose.yml"

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

case "$1" in
  build)
    print_info "Building Docker images..."
    docker-compose -f $COMPOSE_FILE build
    print_success "Build complete!"
    ;;

  up)
    print_info "Starting $PROJECT_NAME services..."
    docker-compose -f $COMPOSE_FILE up -d
    print_success "Services started!"
    print_info "Backend: http://localhost:8000"
    print_info "Frontend: http://localhost:3000"
    print_info "Health check: http://localhost:8000/health"
    ;;

  ingest)
    print_info "Running document ingestion..."
    docker-compose -f $COMPOSE_FILE up -d backend
    docker-compose -f $COMPOSE_FILE exec backend python scripts/ingest.py
    print_success "Ingestion complete!"
    ;;

  down)
    print_info "Stopping $PROJECT_NAME services..."
    docker-compose -f $COMPOSE_FILE down
    print_success "Services stopped!"
    ;;

  logs)
    print_info "Showing logs (press Ctrl+C to exit)..."
    docker-compose -f $COMPOSE_FILE logs -f
    ;;

  backend-logs)
    print_info "Showing backend logs..."
    docker-compose -f $COMPOSE_FILE logs -f backend
    ;;

  frontend-logs)
    print_info "Showing frontend logs..."
    docker-compose -f $COMPOSE_FILE logs -f frontend
    ;;

  clean)
    print_warning "Removing all containers and volumes..."
    docker-compose -f $COMPOSE_FILE down -v
    print_success "Cleanup complete!"
    ;;

  restart)
    print_info "Restarting services..."
    docker-compose -f $COMPOSE_FILE restart
    print_success "Services restarted!"
    ;;

  *)
    echo "RAG QA Chatbot - Docker Helper"
    echo ""
    echo "Usage: $0 {command}"
    echo ""
    echo "Commands:"
    echo "  build           - Build Docker images"
    echo "  up              - Start all services"
    echo "  down            - Stop all services"
    echo "  ingest          - Run document ingestion"
    echo "  logs            - View logs from all services"
    echo "  backend-logs    - View backend logs only"
    echo "  frontend-logs   - View frontend logs only"
    echo "  restart         - Restart all services"
    echo "  clean           - Stop services and remove volumes"
    echo ""
    exit 1
    ;;
esac
