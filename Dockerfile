FROM python:3.11-slim

WORKDIR / app

ENV PYTHONDONTWRITEBYCODE = 1
ENV PYTHONBUFFERED=1
ENV PORT=8080

COPY requirements.txt
RUN pip install --no-cache-dir --upgrade pip \ && pip install --no-cahce-dir -r requirements.txt 

COPY . .

EXPOSE 8080

CMD ["sh", "-c","uvcorn app.main:app --host 0.0.0.0 --port ${PORT: -8080}"]
