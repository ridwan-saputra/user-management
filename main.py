from database import SessionLocal
from crud import create_user, delete_user, get_users, update_user
from database import engine
from models import User

# User.metadata.create_all(engine)
db = SessionLocal()

# user = create_user(db, "budi")
# print(user)
# print(user.id, user.name)
# db.close

# delete_user(db, 4)
users = get_users(db)
for user in users:
    print(user.id, user.name)

# update_user(db, 6, "Agus updated")


db.close()