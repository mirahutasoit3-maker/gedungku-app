FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && pip --default-timeout=1000 install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd -m appuser
USER appuser
EXPOSE 5000
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION PROMETHEUS_MULTIPROC_DIR=/tmp/prometheus
CMD ["gunicorn", "-c", "gunicorn.conf.py", "app:app"]