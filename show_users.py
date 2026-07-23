from app import app
from models.user import User

with app.app_context():

    users = User.query.all()

    for user in users:
        print(user.id, user.name, user.email, user.premium)