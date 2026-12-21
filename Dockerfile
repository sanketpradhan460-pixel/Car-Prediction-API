FROM python:3.12.16

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt


CMD ["uvicorn" ,"app.main:app" ,"--host","--port","8000"]
