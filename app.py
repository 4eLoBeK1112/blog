from flask import Flask, request, redirect, url_for, render_template, session, flash
from sqlalchemy import func
from models.model import Blog, Comment, User, db

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()


@app.context_processor
def inject_user():
    return {'current_user': session.get('user_id')}


@app.route('/')
def index():
    blogs = Blog.query.order_by(Blog.id.desc()).all()
    return render_template('index.html', blogs=blogs)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')

        if not username or not password:
            flash('Username and password are required.')
            return render_template('register.html')

        if User.query.filter(func.lower(User.username) == username).first():
            flash('Username already exists.')
            return render_template('register.html')

        if password != confirm_password:
            flash('Passwords do not match.')
            return render_template('register.html')

        user = User(username=username)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        session['user_id'] = user.id
        session['username'] = user.username
        return redirect(url_for('index'))

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip().lower()
        password = request.form.get('password', '')
        user = User.query.filter(func.lower(User.username) == username).first()

        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            return redirect(url_for('index'))

        flash('Invalid username or password.')

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


@app.route('/blog/<int:blog_id>')
def blog(blog_id):
    blog = Blog.query.get_or_404(blog_id)
    comments = blog.comments
    comments = sorted(comments, key=lambda comment: comment.id, reverse=True)
    return render_template('blog.html', blog=blog, comments=comments)


@app.route('/blog/<int:blog_id>/comment', methods=['POST'])
def add_comment(blog_id):
    blog = Blog.query.get_or_404(blog_id)
    content = request.form.get('content', '').strip()
    if content:
        user_id = session.get('user_id')
        comment = Comment(blog_id=blog.id, content=content, user_id=user_id)
        db.session.add(comment)
        db.session.commit()
    return redirect(url_for('blog', blog_id=blog.id))


@app.route('/blog/new', methods=['GET', 'POST'])
def new_blog():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        if title and content:
            blog = Blog(title=title, content=content)
            db.session.add(blog)
            db.session.commit()
            return redirect(url_for('index'))
    return render_template('new_blog.html')


@app.route('/blog/<int:blog_id>/delete', methods=['POST'])
def delete_blog(blog_id):
    blog = Blog.query.get_or_404(blog_id)
    db.session.delete(blog)
    db.session.commit()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)

