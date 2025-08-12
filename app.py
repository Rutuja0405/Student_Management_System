from flask import Flask, render_template,request,redirect,url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# ✅ Database Configuration (MUST come before db = SQLAlchemy(app))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ✅ Student Model
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    course = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f'<Student {self.name}>'

@app.route('/')
def index():
    students = Student.query.all() #fetches all students from db
    return render_template('index.html',students=students)

#add student route
@app.route('/add',methods=['GET','POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        course = request.form['course']

        #creating student object
        new_student = Student(name=name,email=email,course=course)

        #adding to db
        try:
            db.session.add(new_student)
            db.session.commit()
            return redirect(url_for('index'))
        except:
            return "There was an issue adding the student."
    
    return render_template('add_student.html')

#edit the student data
@app.route('/edit/<int:id>',methods=['GET','POST'])
def edit_student(id):
    student = Student.query.get_or_404(id)

    if request.method == 'POST':
        student.name = request.form['name']
        student.email = request.form['email']
        student.course = request.form['course']

        db.session.commit()
        return redirect(url_for('index'))

    return render_template('edit.html', student=student)

#delete student
@app.route('/delete/<int:id>',methods=['GET','POST'])
def delete_student(id):
   student = Student.query.get_or_404(id)
   db.session.delete(student)
   db.session.commit()  # <-- Without this, the delete won't be saved
   return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # ✅ Creates database.db
    app.run(debug=True)
