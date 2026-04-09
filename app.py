#Flask for web app render_templates for using html and request for collecting data from users,session for remembering the user using the app
from flask import Flask,render_template,request,session
#importing SQLAlchemy as it helps to use database with python commands instead of sql commands
from flask_sqlalchemy import SQLAlchemy
#Redirect sends user to login page and url_for points to route
from flask import redirect,url_for
#creating web app
app=Flask(__name__)
#Mandstoey for session as it convert the information into secret code and prevents tampering
app.secret_key="secret123"
#app configuration:tells flask to use SQlite database named users.db
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///users.db'
# initiaze database:connects flask app to database
db=SQLAlchemy(app)
#create table
class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(100))
    password=db.Column(db.String(100))
@app.route("/",methods=["GET","POST"])
def login():
    if request.method=="POST":
        username=request.form.get("username")
        password=request.form.get("password")
        user=User.query.filter_by(username=username,password=password).first()
        if user:
            session["user_id"]=user.id
            return f"Welcome {username}"
        else:
            return "Invalid credentials"
    return render_template("login.html")
@app.route("/signup",methods=["GET","POST"])
def signup():
    #Did user click signup button
    if request.method=="POST":
        username=request.form.get("username")
        password=request.form.get("password")
        new_user=User(username=username,password=password)
        #session.add prepares the data to insert(temporary)
        db.session.add(new_user)
        #Actually writes the data into Users.db
        db.session.commit()
        return "User Registered Successfully"
    return render_template("signup.html")
class Expense(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    amount=db.Column(db.Float)
    category=db.Column(db.String(100))
    user_id=db.Column(db.Integer)
@app.route("/add_Expense",methods=["GET","POST"])
def add_Expense():
    if "user_id" not in session:
        return "Please login first"
    if request.method=="POST":
        amount=float(request.form.get("amount"))
        category=request.form.get("category")
        new_expense=Expense(amount=amount,category=category,user_id=session["user_id"])
        db.session.add(new_expense)
        db.session.commit()
        return "Expenses added Successfully"
    return render_template("expense.html")
@app.route("/view_Expense",methods=["GET","POST"])
def view_Expense():
    if "user_id" not in session:
        return "Please login first"
    expenses=Expense.query.filter_by(user_id=session["user_id"]).all()
    total=sum([e.amount for e in expenses]) #sum([100,200])
    return render_template("view.html",expenses=expenses,total=total)
@app.route("/delete/<int:id>")
def delete(id):
    if "user_id" not in session:
        return "Please login first"
    expense=Expense.query.get(id)
    db.session.delete(expense)
    db.session.commit()
    return "Expense Deleted"
@app.route("/edit/<int:id>",methods=["GET","POST"])
def edit(id):
    if "user_id" not in session:
        return "Please login first"
    expense=Expense.query.get(id)
    if request.method=="POST":
        expense.amount=float(request.form.get("amount"))
        expense.category=request.form.get("category")
        db.session.commit()
        return "Expense Updated"
    return render_template("edit.html",expense=expense)
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))
with app.app_context():
    db.create_all()
if __name__=="__main__":
    app.run(debug=True)
