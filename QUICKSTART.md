# Быстрый старт

## Установка и первый запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/GeenStack/recon-url-generator.git
cd recon-url-generator
```

### 2. Подготовка входных данных

```bash
# Скопируйте результаты от предыдущих этапов
cp /path/to/domain_final.json ./input/subdomains.json
cp /path/to/port_scan_report.json ./input/ports.json
```

### 3. Запуск

```bash
# Сборка образа
docker-compose build

# Запуск генератора
docker-compose run --rm url-generator
```

### 4. Просмотр результатов

```bash
# Просмотр отчета
cat output/urls.json | jq

# Статистика
cat output/urls.json | jq '.statistics'

# URL для конкретного IP
cat output/urls.json | jq '.results[] | select(.ip=="192.168.1.1")'
```

## Полный pipeline (все 3 этапа)

```bash
# Этап 1: Перечисление поддоменов
cd recon-subdomains-enumeration
docker-compose run --rm subdomain-enum example.com

# Этап 2: Сканирование портов
cd ../recon-port-scanner
cp ../recon-subdomains-enumeration/output/example.com_final.json input/input.json
docker-compose run --rm port-scanner

# Этап 3: Генерация URL
cd ../recon-url-generator
cp ../recon-subdomains-enumeration/output/example.com_final.json input/subdomains.json
cp ../recon-port-scanner/output/port_scan_report_*.json input/ports.json
docker-compose run --rm url-generator

# Результат
cat output/urls.json | jq '.statistics'
```

## Локальный запуск (без Docker)

```bash
# Требуется Python 3.11+
python3 scripts/generate_urls.py input/subdomains.json input/ports.json output/urls.json
```

## Примеры

### Пример 1: Базовое использование

```bash
docker-compose run --rm url-generator
```

### Пример 2: Кастомные пути

```bash
docker-compose run --rm \
  -e SUBDOMAINS_FILE=/app/input/my_subdomains.json \
  -e PORTS_FILE=/app/input/my_ports.json \
  -e OUTPUT_FILE=/app/output/my_urls.json \
  url-generator
```

### Пример 3: Извлечение только URL

```bash
cat output/urls.json | jq -r '.results[].urls[]'
```

### Пример 4: Подсчет URL по IP

```bash
cat output/urls.json | jq '.results[] | {ip: .ip, count: .url_count}'
```
