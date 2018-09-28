FROM python:3.7-alpine

# ensure Alpine Linux includes the necessary packages
RUN apk add --no-cache bash \
        mariadb-connector-c mysql-client \
    && apk add --virtual .build build-base \
        mariadb-connector-c-dev

# install app
WORKDIR /app
COPY requirements.txt /app/
RUN pip install --no-cache-dir -q -r requirements.txt \
    && apk del .build
COPY . /app

EXPOSE 5000
