FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY bot ./bot

# PTB ловит SIGINT для штатного выхода из run_polling(); без этого
# контейнер при рестарте будет грубо убит SIGTERM через grace period.
STOPSIGNAL SIGINT

CMD ["python", "-m", "bot"]
