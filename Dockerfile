FROM python:3.6.4

RUN mkdir -p /app
WORKDIR /app
ADD requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt
ADD . /app

ENV FLASK_ENV=production

EXPOSE 5000
