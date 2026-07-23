from app import app, db
from models.user import User

with app.app_context():

    new_user = User(
        name="Uyen",
        email="pnbu3653@gmail.com",
        premium=False
    )

    db.session.add(new_user)
    db.session.commit()

    print("User added successfully!")