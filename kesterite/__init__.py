import os

from flask import Flask
from flask_contentful import Contentful
from flask_sslify import SSLify


app = Flask(__name__, static_url_path='/static')

app.config.update(
    DEBUG=os.environ.get('FLASK_ENV', 'development') == 'development',
    SECRET_KEY=os.environ.get('FLASK_SECRET_KEY', 'FLASK_SECRET_KEY'),
    CONTENTFUL_SPACE=os.environ.get('CONTENTFUL_SPACE', 'CONTENTFUL_SPACE'),
    CONTENTFUL_ACCESS_TOKEN=os.environ.get('CONTENTFUL_ACCESS_TOKEN', 'CONTENTFUL_ACCESS_TOKEN'),
)

sslify = SSLify(app)
contentful = Contentful(app)


# Views
import kesterite.views  # noqa
