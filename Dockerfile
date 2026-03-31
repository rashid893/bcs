ARG PYTHON_VERSION=3.12
FROM python:${PYTHON_VERSION}-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# 1. Create directories
RUN mkdir -p /app/staticfiles /app/logs

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

COPY . .

# 2. Fix Permissions for logs and database
RUN chmod -R 777 /app/logs /app

EXPOSE 8000

# 3. The "All Apps" Migration Command
# This forces Django to look at every one of your local folders
CMD ["sh", "-c", "python manage.py makemigrations accounts core dictionary culture gallery foods stories blog pages contact --noinput && python manage.py migrate --noinput && python manage.py runserver 0.0.0.0:8000"]