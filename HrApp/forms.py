from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField, IntegerField, PasswordField, DateField, SelectMultipleField, HiddenField, BooleanField
from wtforms.validators import DataRequired, Email, NumberRange, ValidationError, Optional

from datetime import datetime

from flask import session

# from flask_mysqldb import MySQL

# from HrApp import app

# mysql_f = MySQL(app)


# Form classes

# Class for manage_perm page
class ManagePermitForm(FlaskForm): 
    emp_name = SelectField('Ονο/νο Υπαλλήλου',
                           validators=[DataRequired(message="Επιλέξτε υπάλληλο")]) 
    submit = SubmitField('Αναζήτηση')

    # def validate_on_submit(self):
    #     session['emp_name'] = self.emp_name.data
    #     return super(ManagePermitForm, self).validate_on_submit()


# Class for Search Permits page
class SearchPermitForm(FlaskForm):
    emp_name = SelectField('Ονοματεπώνυμο Υπαλλήλου:', validators=[Optional()],  choices=[]) #, choices=[(12, 'Σαρρής Γιάννης'), (16, 'Ξηρός Νίκος')])  
    type_permit = SelectField(u'Τύπος άδειας:', choices=[], validators=[Optional()]) # choices=['Κανονική', 'Γονική', 'Ασθένειας τέκνου'])
    from_date = DateField('Από:', validators=[Optional()])
    until_date = DateField('Έως:', validators=[Optional()])
    submit = SubmitField('Αναζήτηση')

# Class for New Permit
class NewPermitForm(FlaskForm):
    type_permit = SelectField(u'Τύπος άδειας:', choices=[], validators=[DataRequired(message="Εισάγετε το όνομα της άδειας")])
    num_days = IntegerField(label='Ημέρες άδειας:', validators=[NumberRange(min=1, max=99, message="Εισάγετε ημέρες άδειας (1-99)")])
    emp_name = HiddenField('name')
    submit = SubmitField('Καταχώριση')

# Class for New Permit
class DeclarePermitForm(FlaskForm):
    type_permit = StringField(label='Τύπος άδειας', render_kw={'disabled': True})
    from_date = DateField('Από:', validators=[DataRequired("Εισάγετε την ημερομηνία έναρξης της άδειας")])
    until_date = DateField('Έως:', validators=[DataRequired("Εισάγετε την ημερομηνία λήξης της άδειας")])
    num_days = IntegerField(label='Ημέρες άδειας:', validators=[DataRequired("Εισάγετε την ημερομηνία έναρξης της άδεις"), NumberRange(min=1, message="Εισάγετε ημέρες άδειας (1-99)")])
    year = HiddenField('year')
    submit = SubmitField('Καταχώριση')

    # def __init__(self, *args, **kwargs):
    #     super(NewPermitForm, self).__init__(*args, **kwargs)
    #     if 'emp_name' in session:
    #         self.emp_name.data = session.pop('emp_name')

    # def validate_on_submit(self):
    #     return super(NewPermitForm, self).validate_on_submit()


#class for Login Form
class LoginForm(FlaskForm):
    username = StringField(label='Username', 
                            validators=[DataRequired(message="Εισάγετε το όνομα χρήστη")])

    password = PasswordField(label='Password', 
                            validators=[DataRequired(message="Εισάγετε τον κωδικό σας")])
    remember = BooleanField('Remember me?')
    
    submit = SubmitField(label="Είσοδος")


#class for NewEmploy Form
class NewEmployForm(FlaskForm):

    no_mhtroo = IntegerField(label='Αριθμός Μητρώου:', 
                            validators=[DataRequired(message="Εισάγετε τον αριθμό μητρώου του υπαλλήλου")])

    name = StringField(label='Όνομα:', 
                            validators=[DataRequired(message="Εισάγετε το όνομα χρήστη")])

    surname = StringField(label='Επώνυμο:', 
                            validators=[DataRequired(message="Εισάγετε το επώνυμο χρήστη")])

    email = StringField(label='Email:', validators=[Email(message="Εισάγετε email στη σωστή μορφή")])

    category = SelectField(u'Κατηγορία:', choices=['Διοικητικός', 'ΙΔΑΧ', 'ΙΔΟΧ', 'ΕΤΕΠ'])
   
    klados = SelectField(u'Κλάδος:', choices=['ΠΕ Πληροφορικής', 'ΤΕ Βιβλιοθηκονομίας', 'ΤΕ Πληροφορικής'])

    telephone = IntegerField(label='Αριθμός Τηλεφώνου:', 
                    validators=[NumberRange(min=1111, max=9999999, message="Τηλέφωνο εσωτερικό στη μορφή 3975 ή στη μορφή 7723975")])
    
    submit = SubmitField(label="Καταχώριση")
