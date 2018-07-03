The Kesterite website uses [Django](https://www.djangoproject.com/).

Application dependencies
------------------------
The application uses the [pip Package Manager](http://pip.readthedocs.org/en/latest/) to install dependencies.
While in development, you will need to read the dependencies from the following file (includes packages like
`debug_toolbar`):

    $ pip install -r requirements.txt

Configuration
-------------
The application looks for the necessary configuration/credentials in a JSON file at the root folder.

For development, just copy `creds.json.txt` to `creds.json` and fill in the options (only real database information is
strictly necessary).

Once the database configuration is filled in you can generate the necessary tables and load some fixtures using
`manage.py`:

    $ python manage.py migrate

Running the server
------------------
    $ python manage.py runserver

Running spec tests
------------------
    $ python manage.py test kesterite

Coverage of the tests
---------------------
    $ coverage run --source='kesterite' manage.py test kesterite
    $ coverage report -m

Style guide
-----------
Unless otherwise specified, follow
[Django Coding Style](https://docs.djangoproject.com/en/2.0/internals/contributing/writing-code/coding-style/).
Tab size is 4 **spaces**. Maximum line length is 120. All changes should include tests and pass `flake8`.
