from flask import Flask
from flask_sslify import SSLify


app = Flask(__name__, static_url_path='/static')
SSLify(app)


# Views
import kesterite.views  # noqa
