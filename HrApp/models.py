from HrApp import db, login_manager
from flask_login import UserMixin


@login_manager.user_loader
def load_user(user_id):
    return Users.query.get(int(user_id))


class Employee(db.Model):
    __tablename__ = 'employee'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(30), nullable=False)
    surname = db.Column(db.String(30), nullable=False)
    email = db.Column(db.String(30), nullable=False)
    klados = db.Column(db.String(40), nullable=False)
    telephone = db.Column(db.Integer, nullable=False)
    repo = db.Column(db.Boolean, default=False)
    is_deleted = db.Column(db.Boolean, default=False)
    adeia = db.relationship('Usedadeia', backref='employ')

    def __repr__(self):
        return f"{self.id}: {self.surname}"
    
class Users(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key='True')
    login = db.Column(db.String(30))
    password = db.Column(db.String(40), nullable = 'False')
    
    def __repr__(self):
        return f"{self.id}: {self.login}"
    

class Adeies(db.Model):
    __tablename__ = 'adeies'
    id = db.Column(db.Integer, primary_key=True)
    name_a = db.Column(db.String(30), nullable=False)
    transferable = db.Column(db.Boolean, default=False)
    dikaioutai = db.relationship('Dikaioutai', backref='adeies')
        
    def __repr__(self):
        return f"{self.id}: {self.name_a}"
    
class Dikaioutai(db.Model):
    __tablename__ = 'dikaioutai'
    id = db.Column(db.Integer, primary_key=True)
    idemploy = db.Column(db.Integer, db.ForeignKey('employ.id'), nullable=False)
    idadeia = db.Column(db.Integer, db.ForeignKey('adeies.id'), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    numdate = db.Column(db.Integer, nullable=False)


class Usedadeia(db.Model):
    __tablename__ = 'usedadeia'
    id = db.Column(db.Integer, primary_key=True)
    employid = db.Column(db.Integer, db.ForeignKey('employ.id'), nullable=False)
    adeiaid = db.Column(db.Integer, db.ForeignKey('adeies.id'), nullable=False)
    from_date = db.Column(db.Date, nullable=False)
    until_date = db.Column(db.Date, nullable=False)
    numberdays = db.Column(db.Integer, nullable=False)
    year = db.Column(db.Integer, nullable=False)





