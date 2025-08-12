FROM python:3.9-bullseye

ENV PYTHONUNBUFFERED=1

RUN mkdir -p /app
RUN apt-get update && \
    apt-get install -y \
    git curl build-essential libpq-dev && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# For non root user
# RUN useradd --create-home --shell /bin/bash dbt_user
# RUN chown -R dbt_user:dbt_user /app
# USER dbt_user

EXPOSE 8080

CMD ["tail", "-f", "/dev/null"]