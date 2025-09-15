from flask import render_template, request, redirect, url_for, flash, session
from flask.helpers import url_for
from datetime import datetime

import datetime, itertools

from HrApp import app, mysql

from HrApp.forms import NewPermitForm, ManagePermitForm, DeclarePermitForm, SearchPermitForm

def fetch_available_employees ():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM employ WHERE isDeleted<>1 ORDER BY surname ASC;")
    data = cur.fetchall()
    cur.close()
    return data
    
def fetch_available_permits ():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM adeies ORDER BY name_a ASC")
    data = cur.fetchall()
    cur.close()
    return data

def fetch_declared_permits (emp_id):
    today = datetime.date.today()
    year = today.strftime("%Y")

    cur = mysql.connection.cursor()
    select_stmt = ("""SELECT DISTINCT idadeia FROM dikaioutai, adeies 
                      WHERE dikaioutai.idemploy =%s AND dikaioutai.idadeia= adeies.id 
                      AND(dikaioutai.year = %s ); """)
    params = (emp_id, year)
    cur.execute(select_stmt, params)
    data = cur.fetchall()
    cur.close()
    return data


# Manage Permits
@app.route('/manage_perm', methods=['GET', 'POST'])
def manage_perm():

    # Check if user is loggedin
    if 'loggedin' in session:

        # Delete session variables from search_perm route. Just some housecleaning...
        session.pop('search_emp_name', None)
        session.pop('type_permit', None)
        session.pop('from_date', None)
        session.pop('until_date', None)
        session.pop('isSearched', None)

        form = ManagePermitForm()
        newpform = NewPermitForm()
        dpform = DeclarePermitForm()

        data=[]
        emp_name=None

        today = datetime.date.today()

        year = today.strftime("%Y")
        # print(year)

        # Clear the employees SelectField on page load
        form.emp_name.choices = [] 

        form.emp_name.choices += [('', '--Επιλέξτε υπάλληλο--')]
        form.emp_name.choices += [('9999', 'Όλοι')]
        for row in fetch_available_employees():
            form.emp_name.choices += [(row[0], row[2] + ' ' + row[1])]


        # Clear the available_permits SelectField on page load
        newpform.type_permit.choices = []      

        for row in fetch_available_permits():
            newpform.type_permit.choices += [(row[0], row[1])]   
    
    
        if request.method == 'POST' and form.validate_on_submit():      
        
            emp_name = form.emp_name.data

            session['emp_name'] = emp_name
            print(session)

            

            cur = mysql.connection.cursor()

            if emp_name == '9999':
                select_stmt = ("""                      
                            SELECT d.idemploy, a.name_a AS leave_type, d.numdate AS defined_days, COALESCE(SUM(u.numberdays), 0) AS days_taken, d.numdate - COALESCE(SUM(u.numberdays), 0) AS available_days, 
                                    d.year, a.transferable, d.id, a.id
                            FROM dikaioutai d
                            JOIN adeies a ON a.id = d.idadeia
                            LEFT JOIN usedadeia u ON u.adeiaid = d.idadeia AND u.employid =d.idemploy AND u.year = d.year
                            WHERE d.year in (%s, %s-1)
                            GROUP BY a.id, d.year, d.idemploy
                            ORDER BY d.idemploy ASC;
                            """)
                params = (year, year)
                cur.execute(select_stmt, params)
                print("oloi")
            else:
                select_stmt = ("""                      
                            SELECT a.name_a AS leave_type, d.numdate AS defined_days, COALESCE(SUM(u.numberdays), 0) AS days_taken, d.numdate - COALESCE(SUM(u.numberdays), 0) AS available_days, 
                                    d.year, a.transferable, d.id, a.id
                            FROM dikaioutai d
                            JOIN adeies a ON a.id = d.idadeia
                            LEFT JOIN usedadeia u ON u.adeiaid = d.idadeia AND u.employid =%s AND u.year = d.year
                            WHERE d.idemploy =%s AND d.year in (%s, %s-1)
                            GROUP BY a.id, d.year
                            ORDER BY a.name_a ASC; 
                            """)
            
                params = (emp_name, emp_name, year, year)
                cur.execute(select_stmt, params)
                print("enas")
                                       
                                
            # cur.execute(sql_query)      
            data=cur.fetchall() 
            cur.close()
            print("form", emp_name)
            print(data)


        # Show available permits for selected employ
        if 'emp_name' in session:
            print("session", session['emp_name'])
            emp_name = session['emp_name']

        
            form.emp_name.data = session['emp_name']


            # Clear the available_permits SelectField on page load
            newpform.type_permit.choices = []      

            print('AVAILABEL', fetch_available_permits())
            print('DECLARED',fetch_declared_permits(emp_name))

            #flattened_tuple = tuple(num for tup in fetch_declared_permits(emp_name) for num in tup)
            flattened_tuple = tuple(itertools.chain.from_iterable(fetch_declared_permits(emp_name)))
        

            for row in fetch_available_permits():
                if row[0] not in flattened_tuple:
                    newpform.type_permit.choices += [(row[0], row[1])]
                # else: #IS NOT WORKING TRY TO FIX IT
                #     newpform.type_permit.choices += [(row[0], row[1], {'disabled': True})]
        

            cur = mysql.connection.cursor()
        
            if emp_name == '9999':
                select_stmt = ("""                      
                            SELECT d.idemploy, e.surname, e.name, a.name_a AS leave_type, d.numdate AS defined_days, COALESCE(SUM(u.numberdays), 0) AS days_taken, d.numdate - COALESCE(SUM(u.numberdays), 0) AS available_days, 
                                    d.year, a.transferable, d.id, a.id
                            FROM dikaioutai d
                            JOIN adeies a ON a.id = d.idadeia
                            LEFT JOIN usedadeia u ON u.adeiaid = d.idadeia AND u.employid =d.idemploy AND u.year = d.year
                            LEFT JOIN employ e ON e.id=d.idemploy
                            WHERE d.year in (%s, %s-1)
                            GROUP BY a.id, d.year, d.idemploy
                            ORDER BY e.surname, e.name, a.name_a ASC;
                            """)
                params = (year, year)
                cur.execute(select_stmt, params)
                print("oloi")
                new_permit_submit_disabled=True
            else:
                select_stmt = ("""                      
                            SELECT a.name_a AS leave_type, d.numdate AS defined_days, COALESCE(SUM(u.numberdays), 0) AS days_taken, d.numdate - COALESCE(SUM(u.numberdays), 0) AS available_days, 
                                    d.year, a.transferable, d.id, a.id
                            FROM dikaioutai d
                            JOIN adeies a ON a.id = d.idadeia
                            LEFT JOIN usedadeia u ON u.adeiaid = d.idadeia AND u.employid =%s AND u.year = d.year
                            WHERE d.idemploy =%s AND d.year in (%s, %s-1)
                            GROUP BY a.id, d.year
                            ORDER BY a.name_a ASC; 
                            """)
            
                params = (emp_name, emp_name, year, year)
                cur.execute(select_stmt, params)
                print("enas")     
                new_permit_submit_disabled=False
            data=cur.fetchall() 
            print("αυτα τα δατα", data)
            cur.close()

            dpform.type_permit.data=""
            return render_template('perms.html', form=form, dikaioutai=data, sform = newpform, dpform=dpform, year = int(year), 
                                emp_name=emp_name, new_permit_submit_disabled = new_permit_submit_disabled )


            
        return render_template('perms.html', form=form, dikaioutai=data, sform = newpform, dpform=dpform, 
                           year = int(year), emp_name= emp_name, new_permit_submit_disabled = True)
    
    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))
    



# Add new permit. Redirects to Permits (perm.html) page
@app.route('/newepermit', methods=['POST', 'GET'])
def newpermit():

    # Check if user is loggedin
    if 'loggedin' in session:

        form = NewPermitForm()
    
        today = datetime.date.today()

        year = today.strftime("%Y")


        # Clear the available_permits SelectField on page load
        form.type_permit.choices = []      

        # form.type_permit.choices += [(0, 'Όλοι')]
        for row in fetch_available_permits():
            form.type_permit.choices += [(row[0], row[1])]

        if request.method == 'POST' and form.validate_on_submit():      
        
            type_permit = form.type_permit.data
            num_days = form.num_days.data
            
            cur = mysql.connection.cursor()
            print(session['emp_name'], type_permit, num_days)

            if (session['emp_name'] != '9999'): # only add permit to single employee

                insert_stmt = ("INSERT INTO dikaioutai (idemploy, idadeia, year, numdate) "
                        "VALUES (%s, %s, %s, %s)"
                        )
                
                data = (session['emp_name'], type_permit, year, num_days)
                cur.execute(insert_stmt, data)                 
                mysql.connection.commit()
                cur.close()

                flash("Η καταχώριση ολοκληρώθηκε επιτυχώς", "success")      
            else:
                flash("Δεν επιτρέπεται καταχώριση άδειας συνολικά για όλους τους υπαλλήλους", "warning")      

            # if form submitted correctly redirect to employ pages
            return redirect(url_for('manage_perm'))               
                
        return render_template('perms.html', form=form) #, form=form, permits=data)  # , abs_employees=data)
    
    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))
    

@app.route('/declare_perm/<int:idemploy>/<int:idadeia>', methods=['POST']) # pass two parameters idemploy idadeia
def declare_perm(idemploy, idadeia):

    
    # Check if user is loggedin
    if 'loggedin' in session:

        form = DeclarePermitForm()

        today = datetime.date.today()

        thisyear = today.strftime("%Y")

        if request.method == 'POST' and form.validate_on_submit():

            year= form.year.data
            from_date = str(form.from_date.data)
            until_date = str(form.until_date.data)
            num_days = form.num_days.data

            cur = mysql.connection.cursor()
            insert_stmt = ("INSERT INTO `usedadeia` (`employid`, `adeiaid`, `from`, `until`, `numberdays`, `year`) "
                        "VALUES (%s, %s, %s, %s, %s, %s)"
                        )
            data = (idemploy, idadeia, from_date, until_date, num_days, year)
            print(insert_stmt)
            print(data)
            print(until_date)
            cur.execute(insert_stmt, data)                 
            mysql.connection.commit()
            cur.close()
            

            flash("Η καταχώριση ολοκληρώθηκε επιτυχώς", "success")

            return redirect(url_for('manage_perm'))
   
    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))


# Update permit. Redirects to Manage Permits page
@app.route('/modify_perm', methods=['POST', 'GET'])
def modify_perm():

    if 'loggedin' in session:
        
        if request.method == 'POST':
            dikaioutai_id = request.form['id']
            permit_days = request.form['adeia_days']
            
            cur = mysql.connection.cursor()
            cur.execute(
                """
                    UPDATE dikaioutai
                    SET numdate=%s 
                    WHERE id=%s
                """, (permit_days, dikaioutai_id))

            flash("Η ενημέρωση ολοκληρώθηκε επιτυχώς", "success")

            mysql.connection.commit()

            return redirect(url_for('manage_perm'))
    
    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))

@app.route('/update_declared_perm', methods=['POST', 'GET'])
def update_declared_perm():

    if 'loggedin' in session:

        if request.method == 'POST':
            id = request.form['id']
            adeia_from = str(request.form['adeia_from'])
            adeia_until = str(request.form['adeia_until'])
            adeia_days= request.form['adeia_days']

            print(id, adeia_from, adeia_until, adeia_days)

            cur = mysql.connection.cursor()
            update_stmt = ("""
                            UPDATE usedadeia SET `from`=%s, until=%s, numberdays=%s WHERE id=%s 
                        """)
            data = (adeia_from, adeia_until, adeia_days, id)

            print(update_stmt, data)
            cur.execute(update_stmt, data)
    
            flash("Η ενημέρωση ολοκληρώθηκε επιτυχώς", "success")

            mysql.connection.commit()

            return redirect(url_for('search_perm'))
            
    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))


# Delete permit. Redirects to Permits (perm.html) page
@app.route('/delete_perm/<int:perm_data>', methods=['GET'])
def delete_perm(perm_data):
    
    if 'loggedin' in session:

        flash("Η διαγραφή ολοκληρώθηκε", "success")

        print("TO Delete", perm_data)

        cur = mysql.connection.cursor()
        cur.execute(f"DELETE FROM dikaioutai WHERE id='{perm_data}'")
        mysql.connection.commit()

        return redirect(url_for('manage_perm'))

    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))


# route for search leaves
@app.route('/searchperms',  methods=['GET', 'POST'])
def search_perm():

    if 'loggedin' in session:

        session.pop('emp_name', None)

        form = SearchPermitForm()
        data=[]

        # Clear the employees SelectField on page load
        form.emp_name.choices = []      

        form.emp_name.choices += [(0, 'Όλοι')]
        for row in fetch_available_employees():
            form.emp_name.choices += [(row[0], row[2] + ' ' + row[1])]

        # Clear the available_permits SelectField on page load
        form.type_permit.choices = []      

        form.type_permit.choices += [(0, 'Όλοι')]
        for row in fetch_available_permits():
            form.type_permit.choices += [(row[0], row[1])]

        if request.method == 'POST' and form.validate_on_submit():      
        
            emp_name = form.emp_name.data
            type_permit = form.type_permit.data
            from_date = form.from_date.data
            until_date = form.until_date.data

            cur = mysql.connection.cursor()

            print("from form", emp_name, type_permit, from_date, until_date)

            where = "employ.id = usedadeia.employid AND usedadeia.adeiaid = adeies.id"
            
            if emp_name != '0':
                where += f" AND employ.id = '{emp_name}'"

            if type_permit != '0':
                where += f" AND usedadeia.adeiaid = '{type_permit}'"

            if from_date:
                where += f" AND usedadeia.until >= '{from_date}'"  

            if until_date:
                where += f" AND usedadeia.from <= '{until_date}'"

            sql_query = f"""
                            SELECT employ.*, usedadeia.id, usedadeia.from, usedadeia.until, usedadeia.numberdays, adeies.name_a
                            FROM employ, usedadeia, adeies
                            WHERE {where}
                            ORDER BY employ.surname, usedadeia.from
                            """
            
            print(sql_query)
                                
            cur.execute(sql_query)
            data=cur.fetchall() 
            cur.close()
            print(data)      

            # Preserve search form state in session variables
            session['search_emp_name'] = emp_name
            session['type_permit'] = type_permit
            session['from_date'] = from_date
            session['until_date'] = until_date
            session['isSearched'] = True
          

        else:
            if 'isSearched' in session:

                # Retrieve the search form parameters from session variables
                emp_name = session['search_emp_name']
                type_permit = session['type_permit']
                from_date = session.get('from_date')
                until_date = session.get('until_date')

                print("from session", emp_name, type_permit, from_date, until_date)

                # Populate the search form with the retrieved parameters
                form.emp_name.data = emp_name
                form.type_permit.data = type_permit 
                if from_date:   
                    form.from_date.data = datetime.datetime.strptime(from_date, "%a, %d %b %Y %H:%M:%S %Z").date() # to convert from_date string to DateTime object
                if until_date:
                    form.until_date.data = datetime.datetime.strptime(until_date, "%a, %d %b %Y %H:%M:%S %Z").date()

                cur = mysql.connection.cursor()

                from_date=form.from_date.data
                until_date=form.until_date.data

                print("after conversion", emp_name, type_permit, from_date, until_date)

                where = "employ.id = usedadeia.employid AND usedadeia.adeiaid = adeies.id"
            
                if emp_name != '0':
                    where += f" AND employ.id = '{emp_name}'"

                if type_permit != '0':
                    where += f" AND usedadeia.adeiaid = '{type_permit}'"

                if from_date:
                    where += f" AND usedadeia.until >= '{from_date}'"  

                if until_date:
                    where += f" AND usedadeia.from <= '{until_date}'"

                sql_query = f"""
                                SELECT employ.*, usedadeia.id, usedadeia.from, usedadeia.until, usedadeia.numberdays, adeies.name_a
                                FROM employ, usedadeia, adeies
                                WHERE {where}
                                ORDER BY employ.surname, usedadeia.from
                                """
                
                print(sql_query)
                                    
                cur.execute(sql_query)
                data=cur.fetchall() 
                cur.close()       
                
        return render_template('searchperms.html', form=form, permits=data)  # , abs_employees=data)
    
     # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))
    

# Delete permit. Redirects to Permits (perm.html) page
@app.route('/delete_declared_perm/<int:perm_id>', methods=['GET'])
def delete_declared_perm(perm_id):
    
    if 'loggedin' in session:

        flash("Η διαγραφή ολοκληρώθηκε", "success")

        print("TO Delete", perm_id)

        cur = mysql.connection.cursor()
        cur.execute(f"DELETE FROM usedadeia WHERE id='{perm_id}'")
        mysql.connection.commit()

        return redirect(url_for('search_perm'))

    # User is not loggedin redirect to login page
    flash("Πρέπει να συνδεθείτε πρώτα", "warning")
    return redirect(url_for('login'))
    

