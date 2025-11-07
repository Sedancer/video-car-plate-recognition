FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1

# Установка залежностей системи
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libgl1 \
    tesseract-ocr \
    && rm -rf /var/lib/apt/lists/*

# Копіюємо файли
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "main.py"]
