from flask import Flask


app = Flask(__name__, static_url_path='/static')

# Views
import kesterite.views  # noqa
