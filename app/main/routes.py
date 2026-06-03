from flask import Blueprint, render_template, request
from app.models import Post, User

bp = Blueprint('main', __name__)


@bp.route('/')
@bp.route('/index')
def index():
    page = request.args.get('page', 1, type=int)
    posts = Post.query.order_by(Post.timestamp.desc()).paginate(page=page, per_page=10, error_out=False)
    return render_template('main/index.html', posts=posts)


@bp.route('/user/<username>')
def profile(username):
    user = User.query.filter_by(username=username).first_or_404()
    return render_template('main/profile.html', user=user)
