
# 1. Menggunakan Python sebagai image dasar
FROM python:3.12-slim

# 2. Mengatur direktori kerja aplikasi
WORKDIR /app

# 3. Mengatur environment Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 4. Memperbarui package manager dan memasang dependensi sistem
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       libpq5 \
    && rm -rf /var/lib/apt/lists/*

# 5. Menyalin daftar library Python
COPY requirements.txt .

# 6. Memasang seluruh library Python
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# 7. Menyalin source code aplikasi
COPY . .

# 8. Menyediakan port aplikasi Django
EXPOSE 8000
