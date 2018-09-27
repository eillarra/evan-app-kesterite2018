FROM python:3.7-alpine

# ensure Alpine Linux includes the libraries necessary for Django
RUN mkdir /app
WORKDIR /app
RUN apk add --virtual .build \
    build-base \
 && apk add --no-cache \
    bash \
    jpeg-dev zlib-dev \
    mariadb-dev mysql-client

# install app
COPY Pipfile Pipfile.lock /app/
RUN pip install pipenv && pipenv install --deploy --system && apk del .build
COPY . /app

EXPOSE 5000
