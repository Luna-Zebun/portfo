
from flask import Flask , render_template,url_for ,request , redirect
import csv
app = Flask(__name__)

@app.route("/")
def my_home():
    return render_template('index.html')


# @app.route("/templates/index.html")
# def home():
#     return render_template('index.html')


# @app.route("/templates/works.html")
# def works():
#     return render_template('works.html')


# @app.route("/templates/about.html")
# def about():
#     return render_template('about.html')


# @app.route("/templates/contact.html")
# def contant():
#     return render_template('contact.html')


# to be more dynamic
@app.route("/<string:page_name>")
def page(page_name):
    return render_template(page_name)


def write_to_file(data):
    with open('database.txt', mode="a") as database:
        email=data['email']
        subject=data['subject']
        message=data['message']
        file=database.write(f'\n{email} , {subject},{message}')


def write_to_csv(data):
    with open('database2.csv', mode='a', newline='') as database2:
        email=data['email']
        subject=data['subject']
        message=data['message']
        csv_write=csv.writer(database2, delimiter=' ', quotechar=',', quoting=csv.QUOTE_MINIMAL)
        csv_write.writerow([email,subject,message])


    

@app.route('/submit_form', methods=['POST', 'GET'])
def submit_form():
    if request.method =='POST':
        data=request.form.to_dict()
        write_to_csv(data)
        return redirect('/thankyou.html')
    else:
        return "something wrong try again"
    
