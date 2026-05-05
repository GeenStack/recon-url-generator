# Recon URL Generator

> ⚠️ **AI-Generated Tool**: Этот инструмент создан с помощью AI и предназначен для использования в связке с `recon-subdomains-enumeration` и `recon-port-scanner`. Используйте на свой риск и всегда проверяйте результаты.

Инструмент для генерации URL комбинаций из поддоменов и портов. Объединяет результаты работы `recon-subdomains-enumeration` и `recon-port-scanner`.

## Описание

Recon URL Generator - это третий этап в цепочке разведки. Он берет список поддоменов от первой тулзы и HTTP/HTTPS порты от второй тулзы, создавая все возможные комбинации URL (как с доменными именами, так и с IP адресами) для дальнейшего тестирования.

### Требуемые инструменты

Этот инструмент **должен использоваться в связке** с:
1. [recon-subdomains-enumeration](https://github.com/GeenStack/recon-subdomains-enumeration) - для получения списка поддоменов
2. [recon-port-scanner](https://github.com/GeenStack/recon-port-scanner) - для получения списка открытых портов

### Что делает инструмент

1. **Загружает данные** от subdomain enumeration (поддомены по IP)
2. **Загружает данные** от port scanner (открытые порты по IP)
3. **Фильтрует HTTP/HTTPS порты** (80, 443, 8080, 8443, и т.д.)
4. **Генерирует URL комбинации** для каждого поддомена на каждом HTTP порту
5. **Генерирует URL с IP адресами** для каждого HTTP порта
6. **Создает JSON отчет** с группировкой по IP

## Возможности

- ✅ Автоматическое определение HTTP/HTTPS портов
- ✅ Умная генерация URL (стандартные порты без номера)
- ✅ Группировка результатов по IP
- ✅ Подробная статистика
- ✅ JSON отчет для дальнейшей обработки
- ✅ Docker контейнеризация
- ✅ Простая интеграция с предыдущими этапами

## Требования

- Docker
- Docker Compose
- Результаты от recon-subdomains-enumeration
- Результаты от recon-port-scanner

## Установка

```bash
# Клонирование репозитория
git clone https://github.com/GeenStack/recon-url-generator.git
cd recon-url-generator

# Сборка Docker образа
docker-compose build
```

## Использование

### Подготовка входных данных

```bash
# Скопируйте результаты от предыдущих этапов
cp /path/to/domain_final.json ./input/subdomains.json
cp /path/to/port_scan_report.json ./input/ports.json
```

### Запуск

```bash
# Запуск через Docker Compose
docker-compose run --rm url-generator

# Или напрямую через Python (если установлен локально)
python3 scripts/generate_urls.py input/subdomains.json input/ports.json output/urls.json
```

## Структура проекта

```
recon-url-generator/
├── Dockerfile              # Docker образ
├── docker-compose.yml      # Docker Compose конфигурация
├── docker-entrypoint.sh    # Точка входа
├── .gitignore             # Git ignore файл
├── README.md              # Документация
├── scripts/               # Скрипты
│   └── generate_urls.py  # Главный скрипт генерации
├── input/                 # Входные данные
│   ├── subdomains.json   # От recon-subdomains-enumeration
│   └── ports.json        # От recon-port-scanner
└── output/                # Итоговые отчеты
    └── urls.json         # Сгенерированные URL
```

## Формат входных данных

### subdomains.json (от recon-subdomains-enumeration)

```json
{
  "domain": "example.com",
  "ips": [
    {
      "ip": "192.168.1.1",
      "subdomains": [
        "www.example.com",
        "api.example.com",
        "mail.example.com"
      ]
    }
  ]
}
```

### ports.json (от recon-port-scanner)

```json
{
  "hosts": [
    {
      "ip": "192.168.1.1",
      "ports": [
        {
          "port": "80",
          "service": {"name": "http"}
        },
        {
          "port": "443",
          "service": {"name": "https"}
        }
      ]
    }
  ]
}
```

## Формат выходных данных

### urls.json

```json
{
  "scan_date": "2026-05-05T08:13:00Z",
  "tool_info": {
    "name": "recon-url-generator",
    "version": "1.0.0"
  },
  "input_sources": {
    "subdomains": "/app/input/subdomains.json",
    "ports": "/app/input/ports.json"
  },
  "statistics": {
    "total_ips": 1,
    "total_urls": 6
  },
  "results": [
    {
      "ip": "192.168.1.1",
      "url_count": 6,
      "urls": [
        "http://www.example.com",
        "https://www.example.com",
        "http://api.example.com",
        "https://api.example.com",
        "http://mail.example.com",
        "https://mail.example.com"
      ]
    }
  ]
}
```

## Логика определения портов

Инструмент автоматически определяет HTTP/HTTPS порты по следующим критериям:

**HTTP порты:**
- 80, 8080, 8000, 8888, 3000, 5000
- Любой порт с service.name содержащим "http"

**HTTPS порты:**
- 443, 8443
- Любой порт с service.name содержащим "https" или "ssl"

## Логика генерации URL

- **Стандартные порты** (80 для HTTP, 443 для HTTPS) - не указываются в URL
  - `http://example.com` вместо `http://example.com:80`
  - `https://example.com` вместо `https://example.com:443`

- **Нестандартные порты** - указываются явно
  - `http://example.com:8080`
  - `https://example.com:8443`

## Примеры использования

### Полный pipeline

```bash
# Этап 1: Перечисление поддоменов
cd recon-subdomains-enumeration
docker-compose run --rm subdomain-enum example.com
cp output/example.com_final.json ../recon-port-scanner/input/input.json

# Этап 2: Сканирование портов
cd ../recon-port-scanner
docker-compose run --rm port-scanner
cp output/port_scan_report_*.json ../recon-url-generator/input/ports.json

# Этап 3: Генерация URL
cd ../recon-url-generator
cp ../recon-subdomains-enumeration/output/example.com_final.json input/subdomains.json
docker-compose run --rm url-generator
```

### Использование с кастомными файлами

```bash
docker-compose run --rm -e SUBDOMAINS_FILE=/app/input/custom_subdomains.json \
                         -e PORTS_FILE=/app/input/custom_ports.json \
                         -e OUTPUT_FILE=/app/output/custom_urls.json \
                         url-generator
```

## Интеграция с другими инструментами

Сгенерированные URL можно использовать для:

- **Web сканирования** (nikto, whatweb, wappalyzer)
- **Скриншотов** (aquatone, eyewitness)
- **Fuzzing** (ffuf, gobuster)
- **Vulnerability scanning** (nuclei, burp suite)
- **Content discovery** (dirsearch, feroxbuster)

## Производительность

- Обработка 1000 поддоменов: ~1 секунда
- Генерация 10000 URL: ~2 секунды
- Минимальное использование памяти
- Нет сетевых запросов (только обработка данных)

## Устранение неполадок

### Ошибка "Subdomains file not found"

Убедитесь, что файл находится в правильной директории:

```bash
ls -la input/subdomains.json
```

### Ошибка "Ports file not found"

Убедитесь, что файл находится в правильной директории:

```bash
ls -la input/ports.json
```

### Пустой результат

Проверьте, что:
1. В данных от port scanner есть HTTP/HTTPS порты
2. IP адреса совпадают в обоих файлах
3. У IP есть поддомены в файле subdomains.json

## Лицензия

MIT License

## Автор

GeenStack

## Поддержка

Если у вас возникли проблемы или вопросы, создайте issue в репозитории GitHub.
