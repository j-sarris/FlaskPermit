from flask import render_template, request, redirect, url_for, flash, session
from flask.helpers import url_for


from HrApp.forms import NewEmployForm 

from HrApp import app, mysql


# Manage Employees main page. List all employees in a table
@app.route('/employee')
def manage_emp():

    # Check if user is loggedin
    if 'loggedin' in session:

        # Delete session variables from other routes. Just some housecleaning...
        session.pop('emp_name', None)
        session.pop('search_emp_name', None)
        session.pop('type_permit', None)
        session.pop('from_date', None)
        session.pop('until_date', None)
        session.pop('isSearched', None)
            
        form = NewEmployForm()
    
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM employ WHERE isDeleted<>1 ORDER BY surname, name ASC")
        data = cur.fetchall()
        cur.close()      
            
        return render_template('employee.html', employees=data, form=form)
    
    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))
    

# Add new employee. Redirects to Manage Employees (employee.html) page
@app.route('/newemployee', methods=['GET', 'POST'])
def newemployee():

    # Check if user is loggedin
    if 'loggedin' in session:

        form = NewEmployForm()

        if request.method == 'POST' and form.validate_on_submit():

            no_mhtroo = form.no_mhtroo.data
            name = form.name.data
            surname = form.surname.data
            email = form.email.data
            category = form.category.data
            klados = form.klados.data
            tel = form.telephone.data

            cur = mysql.connection.cursor()
            insert_stmt = ("INSERT INTO employ (id, name, surname, email, category, klados, telephone) "
                        "VALUES (%s, %s, %s, %s, %s, %s,%s)"
                        )
            
            data = (no_mhtroo, name, surname, email, category, klados, tel)
            cur.execute(insert_stmt, data)
            mysql.connection.commit()
            cur.close()
        
            flash("Ο υπάλληλος προστέθηκε επιτυχώς στη βάση.", "success")

            # if form submitted correctly redirect to employ pages
            return redirect(url_for('manage_emp'))

        # if form is not submitted (page called by GET method) show the form
        return render_template('newemployee.html', form=form)
    
    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))


# Update employee. Redirects to Manage Employees (employee.html) page
@app.route('/update_emp/', methods=['POST', 'GET'])
def update_emp():
    
    # Check if user is loggedin
    if 'loggedin' in session:

        
        if request.method == 'POST':
            am_data = request.form['am']
            firstname = request.form['firstname']
            surname = request.form['surname']
            email = request.form['email']
            category = request.form['category']
            klados = request.form['klados']
            telephone = request.form['telephone']
        
            cur = mysql.connection.cursor()
            update_stmt = ("UPDATE employ SET name=%s, surname=%s, email=%s, category=%s, klados=%s, telephone=%s WHERE id=%s "
                            )
            data = (firstname, surname, email, category, klados, telephone, am_data)
            cur.execute(update_stmt, data)
    
            flash("Η ενημέρωση ολοκληρώθηκε επιτυχώς", "success")

            mysql.connection.commit()

            return redirect(url_for('manage_emp'))
         
    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))


# Delete employee. Redirects to Manage Employees (employee.html) page
@app.route('/delete_emp/<int:am_data>', methods=['GET'])
def delete_emp(am_data):

    # Check if user is loggedin
    if 'loggedin' in session:
        
        flash("Η διαγραφή ολοκληρώθηκε", "success")

        cur = mysql.connection.cursor()
        cur.execute("UPDATE employ SET isDeleted=1 WHERE id=%s", (am_data, ))
        mysql.connection.commit()

        return redirect(url_for('manage_emp'))
    
    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))