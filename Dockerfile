FROM python:3.10-slim

WORKDIR /app

COPY . .

# Bug: dependencies not installed
# RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 5000

CMD ["python", "app.py"]
