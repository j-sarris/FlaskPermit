# ----------------------------------------------------------------------------------
# TO DO
# - Import and use SQLAlchemy instead of direct SQL queries. Maybe SQLite as well
# - Better modal message to replace javascript alert on delete
# - Modals, WTForms, Validators
# - Tuple row.1, row.name
# - Monthly report
# - Automate Backup process
#-----------------------------------------------------------------------------------

from flask import render_template, request, redirect, url_for, flash, session
from flask.helpers import url_for
#from flask_login import login_user, current_user, logout_user
from HrApp.forms import LoginForm, NewEmployForm, SearchPermitForm, ManagePermitForm, NewPermitForm, DeclarePermitForm # UpdateEmployForm  #PermitForm

from HrApp import app, mysql, bcrypt

from datetime import date

import datetime, itertools

# Routes

# Index Page
@app.route('/')
def index():
    if 'loggedin' in session:

        # Delete session variables from other routes. Just some housecleaning...
        session.pop('emp_name', None)
        session.pop('search_emp_name', None)
        session.pop('type_permit', None)
        session.pop('from_date', None)
        session.pop('until_date', None)
        session.pop('isSearched', None)

        return redirect(url_for('manage_emp'))
    
    return redirect(url_for('login'))


# Invalid URL
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


# Login page
@app.route('/login', methods=['GET', 'POST'])
def login():

    form = LoginForm()

    if request.method == 'POST' and form.validate_on_submit():
        username = form.username.data
        password = form.password.data

        cur = mysql.connection.cursor()
        select_stmt = ("SELECT * FROM users WHERE login=%s; ") 
        params = (username, )
        cur.execute(select_stmt, params)
        account = cur.fetchone()
        cur.close()
        print(f"data{account}")

        if account and bcrypt.check_password_hash(account[2], password):
            flash(f"Ο χρήστης {username} συνδέθηκε με επιτυχία!", "success")
            # Create session data, we can access this data in other routes
            session['loggedin'] = True
            session['id'] = account[0]
            session['username'] = account[1]

            return redirect(url_for('manage_emp'))

        else:
            flash(f"Λάθος όνομα ή κωδικός.", "warning")

    return render_template('login.html', form=form)


# Logout page
@app.route('/logout')
def logout():
    # Remove session data, this will log the user out
   session.pop('loggedin', None)
   session.pop('id', None)
   session.pop('username', None)

   # Delete session variables from all routes. Just some housecleaning...
   session.pop('emp_name', None)
   session.pop('search_emp_name', None)
   session.pop('type_permit', None)
   session.pop('from_date', None)
   session.pop('until_date', None)
   session.pop('isSearched', None)


   return redirect(url_for('login'))


@app.route('/dayperms')
def day_perm():

    # Check if user is loggedin
    if 'loggedin' in session:

        # Delete session variables from otherh routes. Just some housecleaning...
        session.pop('emp_name', None)
        session.pop('search_emp_name', None)
        session.pop('type_permit', None)
        session.pop('from_date', None)
        session.pop('until_date', None)
        session.pop('isSearched', None)

        cur = mysql.connection.cursor()
        today = date.today()
        
        # SELECT QUERY
        cur.execute(f"""
                SELECT employ.name, employ.surname, usedadeia.id, usedadeia.from, usedadeia.until, usedadeia.numberdays, adeies.name_a
                FROM employ, usedadeia, adeies
                WHERE employ.id = usedadeia.employid AND usedadeia.adeiaid = adeies.id
                AND usedadeia.until>='{today}' AND usedadeia.from<='{today}'
                ORDER BY employ.surname, usedadeia.from 
                """)

        data=cur.fetchall() 
        cur.close()

        print(data)

        return render_template('dayperms.html', abs_employees=data, today=today)
     
    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))
