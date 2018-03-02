from kesterite import app


@app.route('/')
def index():
    return 'Kesterite Workshop website.'
