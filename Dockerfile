FROM python:3.11-slim

# Установка переменных окружения
ENV PYTHONUNBUFFERED=1

# Создание рабочих директорий
WORKDIR /app
RUN mkdir -p /app/scripts /app/input /app/output /app/logs

# Копирование скриптов
COPY scripts/ /app/scripts/
COPY docker-entrypoint.sh /app/

# Установка прав на выполнение
RUN chmod +x /app/scripts/*.py /app/docker-entrypoint.sh

# Точка входа
ENTRYPOINT ["/app/docker-entrypoint.sh"]
