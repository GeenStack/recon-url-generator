#!/bin/bash

set -e

echo "Starting Recon URL Generator..."

# Проверка наличия входных файлов
SUBDOMAINS_FILE="${SUBDOMAINS_FILE:-/app/input/subdomains.json}"
PORTS_FILE="${PORTS_FILE:-/app/input/ports.json}"
OUTPUT_FILE="${OUTPUT_FILE:-/app/output/urls.json}"

if [ ! -f "$SUBDOMAINS_FILE" ]; then
    echo "Error: Subdomains file not found: $SUBDOMAINS_FILE"
    exit 1
fi

if [ ! -f "$PORTS_FILE" ]; then
    echo "Error: Ports file not found: $PORTS_FILE"
    exit 1
fi

# Запуск генератора URL
python3 /app/scripts/generate_urls.py "$SUBDOMAINS_FILE" "$PORTS_FILE" "$OUTPUT_FILE"
