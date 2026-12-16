FROM python:3.14.10-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN python3 -m pip install --no-cache-dir -r requirements.txt

RUN groupadd -g 10001 appgroup && useradd -u 10001 -g appgroup -M appuser

COPY src /app/src
ARG APP_VERSION=local
ENV APP_VERSION=${APP_VERSION}
USER 10001
EXPOSE 8000

CMD ["python3","-m","uvicorn","src.main:app","--host","0.0.0.0","--port","8000"]