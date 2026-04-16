# Lab 3 / 4: Dockerfile for Wine Quality API
# Student: Rishi Jain
# Roll No: 2022BCD0007

FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN mkdir -p app/artifacts

EXPOSE 8000

LABEL maintainer="2022BCD0007 - Rishi Jain"
LABEL roll_no="2022BCD0007"

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
