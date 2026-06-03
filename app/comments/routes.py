from flask import Blueprint, redirect, url_for, request, flash
from app import db
from app.models import Comment, Post
from flask_login import login_required, current_user

bp = Blueprint('comments', __name__)


@bp.route('/add/<int:post_id>', methods=['POST'])
@login_required
def add(post_id):
    post = Post.query.get_or_404(post_id)
    body = request.form.get('body')
    if not body:
        flash('Comment cannot be empty.')
    else:
        comment = Comment(body=body, author=current_user, post=post)
        db.session.add(comment)
        db.session.commit()
    return redirect(url_for('posts.view', post_id=post_id))
