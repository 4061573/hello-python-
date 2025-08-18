FROM python:3.12-slim

WORKDIR /app

COPY pam_api.py .
COPY dto.py .

RUN pip install flask

EXPOSE 5000

CMD ["python3", "pam_api.py"]
