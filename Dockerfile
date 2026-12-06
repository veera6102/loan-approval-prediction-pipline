
# Python base image
FROM python:3.11-slim

# Create a non-root user
RUN useradd -m -u 1000 user

# Set working directory
WORKDIR /app

# Copy requirements
COPY --chown=user ./requirements.txt requirements.txt

# Install dependencies
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# Copy project files
COPY --chown=user . /app

# Set environment
ENV HOME=/home/user
ENV PATH=/home/user/.local/bin:$PATH

# Run application as non-root user
USER user

# Hugging Face default application port
EXPOSE 7860

# Start FastAPI
CMD ["uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "7860"]
