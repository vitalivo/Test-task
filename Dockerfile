# Dockerfile
FROM python:3.11-slim
WORKDIR /app
# Устанавливаем все нужные библиотеки
RUN pip install dnspython requests
COPY . /app
CMD ["python3", "email_validator.py"]