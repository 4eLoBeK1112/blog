# Blog

A small Flask blog application with user accounts, blog posts, comments, and SQLite storage.

## Features

- Create and view blog posts
- Add and delete blog posts
- Register an account and log in or out
- Password hashing with Werkzeug
- Case-insensitive unique usernames
- Add comments to individual blog posts
- Display the author of each comment
- Delete comments automatically when their blog post is deleted

## Requirements

- Python 3.12 or newer
- Flask
- Flask-SQLAlchemy
- Werkzeug

The project already includes a virtual environment in `.venv`.

## Run on Windows

From Git Bash:

```bash
source .venv/Scripts/activate
python app.py
```

From PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python app.py
```

Then open <http://127.0.0.1:5000> in a browser.

If the virtual environment does not have the dependencies installed, run:

```bash
python -m pip install Flask Flask-SQLAlchemy Werkzeug
```

## Main Pages

- `/` - list blog posts
- `/blog/new` - create a blog post
- `/blog/<id>` - view a blog post and its comments
- `/register` - create an account
- `/login` - log in
- `/logout` - log out

## Database

The application uses SQLite and creates its tables automatically when it starts. The database file is stored in Flask's instance directory.

To reset local development data, stop the app and remove the SQLite database from `instance/`, then start the app again.

## Testing

Run the included tests with:

```bash
python -m unittest discover -s tests -v
```

## Security Note

The application currently uses a development secret key in `app.py`. Set a strong private `SECRET_KEY` before deploying the application publicly, and do not commit secrets to source control.
