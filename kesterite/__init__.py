import os

from flask import Flask
from flask_assets import Environment, Bundle
from flask_caching import Cache
from flask_contentful import Contentful
from flask_sslify import SSLify


YEAR_IN_SECONDS = 60 * 60 * 24 * 365


app = Flask(__name__, static_url_path='/static')

app.config.update(
    DEBUG=os.environ.get('FLASK_ENV', 'development') == 'development',
    SECRET_KEY=os.environ.get('FLASK_SECRET_KEY', 'FLASK_SECRET_KEY'),
    CONTENTFUL_SPACE=os.environ.get('CONTENTFUL_SPACE', 'CONTENTFUL_SPACE'),
    CONTENTFUL_ACCESS_TOKEN=os.environ.get('CONTENTFUL_ACCESS_TOKEN', 'CONTENTFUL_ACCESS_TOKEN'),
)

if 'REDIS_URL' in os.environ:
    app.config['DEBUG'] = False
    CACHE_CONFIG = {
        'CACHE_TYPE': 'redis',
        'CACHE_REDIS_URL': os.environ.get('REDIS_URL'),
    }
else:
    app.config['DEBUG'] = True
    CACHE_CONFIG = {'CACHE_TYPE': 'simple'}


cache = Cache(app, config=CACHE_CONFIG)
sslify = SSLify(app)
contentful = Contentful(app)


# assets
assets = Environment(app)
assets.url = app.static_url_path
assets.register('main_css', Bundle('scss/main.scss', filters='pyscss', output='css/main.css'))


# views
import kesterite.views  # noqa
