from models.user import User

class UserRepository:
    def create_user(self, db, name, email):
        user=User(
            name=name,
            email=email
        )
    
        db.add(user)
        db.commit()
        db.refresh(user)
        
        return user