from flask import (
    Flask,
    request,
    redirect,
    url_for,
    render_template
)

import os

from server.database import DBMS

db = DBMS()

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = os.urandom(24)

@app.get('/', methods=['GET'])
@app.get('/index')
def index():
    return {
        'code': 200,
        'description': 'Welcome to the ATAY Backend/Serverside.'
    }

@app.route('/login', methods=['POST'])
def login():
    if request.method == 'POST':
        sql_query = 0
        if sql_query in [None, False]:
            return {
                "path": '/login',
                "message": "Cannot log in. Please try again."
            }
        else:
            return sql_query
    else:
        return {
            "path": '/login',
            "message": "Method is not allowed"
        }
@app.route('/addStructure', methods=['POST'])
def addStructure():
    #TODO: implement here.
    pass

@app.route('/getStructure', methods=['POST'])
@app.route('/getStrucutre/<string:_id>', methods=['GET'])
def getStructure(_id: str):
    if request.method == 'GET':
        if _id != None:
            return db.FindStructure(_id)
        else:
            return {
                "path": '/getStructure',
                'message': 'Structure not found.'
            }
    if request.method == 'POST':
        #TODO: implement here.
        pass

@app.route('/addComplaint', methods=['POST'])
def add_complaint():
    #TODO: implement here.
    pass

@app.route('/deleteComplaint', methods=['POST'])
def delete_complaint():
    #TODO: implement here.
    pass

@app.route('/dataEntryPoint', methods=['POST'])
def dataEntryPoint():
    #TODO: implement here.
    pass
