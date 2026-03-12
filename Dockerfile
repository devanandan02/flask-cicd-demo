FROM python:3.11-slim

WORKDIR /app

# Copy requirements FIRST — enables Docker layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code AFTER installing deps
COPY . .

EXPOSE 8080
CMD ["python", "app.py"]