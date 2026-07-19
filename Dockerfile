FROM python:3.12-slim

WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Environment variables
ENV HOST=0.0.0.0
ENV PORT=8080
ENV DEBUG=True

EXPOSE 8080

CMD ["python", "main.py"]
