@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST" and "username" in request.form and "password" in request.form:
        username = request.form['username']
        password = request.form['password']
        mydb = mysql.connector.connect(
            host = "remotemyql.com",
            user = "Rz8hqnldk4",
            password = "nd0wk03xc0",
            database = "Rz8hqnldk4"
        )
        mycursor = mydb.cursor()
        mycursor.execute("SELECT * FROM logindetails WHERE Name = %s and password =%s", (username,password))
        account = mycursor.fetchone()
        if account:
            print('Login success')
            name = account[1]
            id = account[0]
            msg = 'Logged in Successfully'
            print('Login Successful!')
            return render_template('index.html', msg=msg, name=name, id=id)
        else:
            msg= 'Incorrect Credentials. Kidly check'
            return render_template('login.html', msg=msg)
    else:
        return render_tempalte('login.html')