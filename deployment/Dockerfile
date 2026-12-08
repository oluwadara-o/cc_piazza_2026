FROM python:3.12-slim

COPY . /app/
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# RUN -–mount=type=secret,id=jwt_token,env=JWT_TOKEN
# Useful later for persistent data
RUN mkdir -p /data

#COPY main.py .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
