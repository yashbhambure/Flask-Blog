from flask import Blueprint, render_template, redirect, url_for, flash, request
from app.posts.forms import PostForm
from app import db
from app.models import Post
from flask_login import current_user, login_required

bp = Blueprint('posts', __name__)


@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    form = PostForm()
    if form.validate_on_submit():
        post = Post(title=form.title.data, body=form.body.data, author=current_user)
        db.session.add(post)
        db.session.commit()
        flash('Post created.')
        return redirect(url_for('main.index'))
    return render_template('posts/create_post.html', form=form)


@bp.route('/<int:post_id>')
def view(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('posts/post.html', post=post)
