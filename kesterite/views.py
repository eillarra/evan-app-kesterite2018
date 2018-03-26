from flask import render_template

from kesterite import app


@app.route('/')
def index():
    return render_template('homepage.html')
