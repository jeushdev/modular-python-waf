FROM python:3.11-slim

# Force Python to print everything instantly to Docker logs
ENV PYTHONUNBUFFERED=1
# Listen inside the container; publish the port on 127.0.0.1 (see README).
ENV HOST=0.0.0.0

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "run.py"]