from flask import Blueprint, request
from .extensions import db

bp = Blueprint('tasks', __name__, url_prefix='/tasks')

class Task(db.Model):
    __tablename__ = 'tasks'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    done = db.Column(db.Boolean, nullable=False, default=False)

    def data(self):
        return dict(id=self.id, title=self.title, done=self.done)

@bp.get('/health')
def health():
    return {'tasks':'ok'}

@bp.get('')
def index():
    return [t.data() for t in db.session.scalars(db.select(Task).order_by(Task.id))]

@bp.post('')
def add():
    data = request.get_json()
    title = data.get('title') if isinstance(data, dict) else None
    if not isinstance(title, str) or not 1 <= len(title.strip()) <= 120:
        return {'error':'title must contain 1 to 120 characters'}, 400
    task = Task(title=title.strip())
    db.session.add(task)
    db.session.commit()
    return task.data(), 201
