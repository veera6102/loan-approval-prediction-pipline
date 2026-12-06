
FROM python:3.11-slim

RUN useradd -m -u 1000 user

WORKDIR /app

COPY --chown=user ./requirements.txt requirements.txt

RUN pip install --no-cache-dir --upgrade -r requirements.txt

COPY --chown=user . /app

# Create writable directory required by config.py
RUN mkdir -p /app/dataset/processed && chown -R user:user /app/dataset

ENV HOME=/home/user
ENV PATH=/home/user/.local/bin:$PATH

USER user

EXPOSE 10000

CMD ["sh", "-c", "uvicorn api.app:app --host 0.0.0.0 --port ${PORT:-10000}"]
