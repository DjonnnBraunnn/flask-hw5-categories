from app import db

class Category(db.Model):
    __tablename__ = "categories"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)

    questions = db.relationship("Question", backref="category", lazy=True)

    def __repr__(self):
        return f"<Category id={self.id} name={self.name!r}>"


class Question(db.Model):
    __tablename__ = "questions"
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(255), nullable=False)

    # new in HW5: FK to Category
    category_id = db.Column(db.Integer, db.ForeignKey("categories.id"), nullable=True)

    def __repr__(self):
        return f"<Question id={self.id} text={self.text!r}>"
