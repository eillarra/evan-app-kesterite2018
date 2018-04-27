FROM python:3.6-alpine3.7

# install app
RUN mkdir /app
WORKDIR /app
COPY Pipfile Pipfile.lock /app/
RUN pip install pipenv && pipenv install --deploy --system
COPY . /app

ENV FLASK_ENV=production

EXPOSE 5000
