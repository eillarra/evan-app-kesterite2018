from flask import render_template

from kesterite import app, contentful


def get_blocks(page):
    return {block.key: block for block in page.blocks}


@app.route('/')
def index():
    return render_template('homepage.html', blocks=get_blocks(contentful.entry('page', {'fields.path': '/'})))
