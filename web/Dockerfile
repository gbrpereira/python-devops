FROM python:3.7-slim

# Prevent Python from writing .pyc files and enable unbuffered output
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Set work directory
WORKDIR /app

# System deps for building psycopg2 and other native packages
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       build-essential \
       libpq-dev \
       netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies first (better layer caching)
COPY requeriments.txt /app/requeriments.txt
RUN pip install --no-cache-dir -r requeriments.txt

# Copy application code
COPY . /app

# Expose port for Gunicorn/Django
EXPOSE 8080

# Default command (can be overridden)
COPY entrypoint.sh /usr/local/bin/entrypoint.sh
# Normalize line endings in case the file was edited on Windows (CRLF -> LF)
RUN sed -i 's/\r$//' /usr/local/bin/entrypoint.sh \
    && chmod +x /usr/local/bin/entrypoint.sh

CMD ["/usr/local/bin/entrypoint.sh"]


