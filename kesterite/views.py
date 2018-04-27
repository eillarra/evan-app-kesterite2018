import json
import os

from flask import Response, request, render_template, send_from_directory

from kesterite import app, cache, contentful, YEAR_IN_SECONDS


def get_blocks(path: str):
    page = contentful.entry('page', {'fields.path': path})
    return {block.key: block for block in page.blocks}


@app.route('/')
@cache.cached(timeout=YEAR_IN_SECONDS)
def home():
    return render_template('home.html', blocks=get_blocks('/'))


@app.route('/venue/')
@cache.cached(timeout=YEAR_IN_SECONDS)
def venue():
    return render_template('venue.html', blocks=get_blocks('/venue/'))


@app.route('/hooks/cc/', methods=['POST'])
def clear_cache():
    if request.headers.get('X-Space', None) != app.config['CONTENTFUL_SPACE']:
        res = {'msg': 'Forbidden'}
    else:
        cache.clear()
        res = {'msg': 'Cache cleared!'}

    return Response(response=json.dumps(res), status=res['status'], mimetype='application/json')


@app.route('/favicon.ico')
def favicon():
    return send_from_directory(os.path.join(app.root_path, 'static'), 'favicon.ico')
