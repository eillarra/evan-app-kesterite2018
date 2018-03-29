FROM python:3.6.4-alpine3.7

# install Pipenv
RUN pip install --upgrade pip && pip install pipenv

# install app
RUN set -ex && mkdir /app
WORKDIR /app
COPY Pipfile Pipfile.lock /app/
RUN set -ex && pipenv install --deploy --system
COPY . /app

ENV FLASK_ENV=production

EXPOSE 5000
