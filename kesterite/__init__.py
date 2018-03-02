from flask import Flask


app = Flask(__name__)

# Views
import kesterite.views  # noqa
