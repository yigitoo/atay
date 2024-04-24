from flask import (
    Flask,
    request,
    redirect,
    url_for,

    send_file,

    jsonify,
    make_response
)

# For Requst Responses
from errors import Error

# For Database Clients
from database import (
    db,
    User,
    Structure,
    CardStatus,
    CardDataset
)
import sqlalchemy as sa

# For password security and generate unique IDs
import uuid
from  werkzeug.security import generate_password_hash, check_password_hash

# imports for PyJWT authentication
import jwt
from datetime import datetime, timedelta, UTC

# For access to the .env.* files
from dotenv import dotenv_values

import os
from functools import wraps

app = Flask(__name__, template_folder=None, static_folder='static')
app._config = {
    **os.environ,  # override loaded values with environment variables
    **dotenv_values(".env.shared"),  # load shared development variables
    **dotenv_values(".env.local"),  # load sensitive variables
}
app.config['SECRET_KEY'] = app._config.get('SECRET_KEY')
cfg = app._config

app.config['SQLALCHEMY_DATABASE_URI'] = sa.URL.create(
    cfg['DIALECT']+'+'+cfg['DRIVER'],
    username=cfg['USERNAME'], password=cfg['PASSWORD'],
    host=cfg['HOST'], port=cfg['PORT'],
    database=cfg['DB_NAME']
)

del cfg

db.init_app(app)
db.app = app

#--------------------------

@app.get('/')
@app.get('/index')
def index():
    return {
        'code': 200,
        'description': 'Welcome to the ATAY Backend/Serverside.'
    }

# For favicon.ico service.
@app.route('/favicon.ico')
def favicon():
    return make_response(send_file(os.path.join(
            app.root_path,
            app.static_folder+'/ATAY.png' # or /favicon.ico | i prefer this.
        )),
        200
    )

@app.route('/robots.txt')
def robots_txt():
    return send_file(os.path.join(
            app.root_path,
            app.static_folder
        )+'/robots.txt'), 200


#--------------------------

# decorator for verifying the JWT
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        # jwt is passed in the request header
        if 'x-access-token' in request.headers:
            token = request.headers['x-access-token']
        # return 401 if token is not passed
        if not token:
            return jsonify({'message' : 'Token is missing!'}), 401

        # decoding the payload to fetch the stored details
        data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])

        current_user = User.query \
            .filter_by(user_id = data['user_id']) \
            .first()
        # returns the current logged in users context to the routes
        return  f(current_user, *args, **kwargs)

    return decorated

# route for logging user in
@app.route('/login', methods =['POST'])
def login():
    # creates dictionary of form data
    auth = request.get_json()

    if not auth or not auth.get('email') or not auth.get('password'):
        # returns 401 if any email or / and password is missing
        return make_response(
            'Could not verify!\n',
            401,
            {'WWW-Authenticate' : 'Basic realm ="Login required!"'}
        )

    user = User.query.filter_by(
            email = auth.get('email')
        ).first()

    if not user:
        # returns 401 if user does not exist
        return make_response(
            'Could not verify!\n',
            401,
            {'WWW-Authenticate' : 'Basic realm ="User does not exist!"'}
        )

    if check_password_hash(user.password, auth.get('password')):
        # generates the JWT Token
        token = jwt.encode({
            'user_id': user.user_id,
            'exp' : datetime.now(UTC) + timedelta(minutes = 30)
        }, app.config['SECRET_KEY'])

        return make_response(jsonify({'token' : token}), 201)
    # returns 403 if password is wrong
    return make_response(
        'Could not verify!\n',
        403,
        {'WWW-Authenticate' : 'Basic realm ="Wrong Password!"'}
    )

# signup route
@app.route('/signup', methods =['POST'])
def signup():
    # creates a dictionary of the form data
    data = request.get_json()

    # gets name, email and password
    name, email = data.get('name'), data.get('email')
    password = data.get('password')

    # checking for existing user
    user = User.query\
        .filter_by(email = email)\
        .first()
    if not user:
        # database ORM object
        user = User(
            user_id = str(uuid.uuid4()),
            name = name,
            email = email,
            password = generate_password_hash(password),
        )
        # insert user
        db.session.add(user)
        db.session.commit()

        return make_response('Successfully registered.', 201)
    else:
        # returns 202 if user already exists
        return make_response('User already exists. Please Log in.', 202)

@app.route('/getAllUsers', methods =['GET'])
@token_required
def get_all_users(session_user: User):
    # querying the database
    # for all the entries in it
    users = User.query.all()
    # converting the query objects
    # to list of jsons
    output = []
    for user in users:
        # appending the user data json
        # to the response list
        output.append({
            'user_id': user.user_id,
            'name' : user.name,
            'email' : user.email,
            'created_at' : user.created_at,
            'updated_at' : user.updated_at
        })

    return jsonify({'users': output})

@app.route('/addStructure', methods =['POST'])
@token_required
def add_structure(session_user: User):
    payload = request.get_json()

    if not payload:
        return make_response(
            'Could not verify!\n',
            401,
            {'WWW-Authenticate' : 'Basic realm ="Structure payload is not properly true!"'}
        )

    payload_must_have_keylist = [
        'added_by', 'struct_address',
        'lat', 'lng'
        'x_length', 'y_length', 'z_length'
    ]

    lat, lng = "", ""
    
    for key in payload_must_have_keylist:

        if key not in payload.keys():

            if (key == "coordinates") and (payload.get('coordinates') not in [None, '']):
                lat, lng = payload.get('coordinates').split(';')
            else:
                return make_response(
                    'We could not add structure for insufficient or incorrect JSON keys!',
                    401,
                    {'WWW-Authenticate' : 'Basic realm ="Structure keys are not added properly!"'}
                )
            

    lat, lng = payload.get('lat'), payload.get('lng')
        
    
    if "card_count" in payload.keys():
        structure = Structure(
            added_by = payload.get('added_by'),
            struct_address = payload.get('struct_address'),
            coordinates = lat+';'+lng,
            x_length = payload.get('x_length'),
            y_length = payload.get('y_length'),
            z_length = payload.get('z_length'),
            card_count = payload.get('card_count')
        )

        db.session.add(structure)
        db.session.commit()

    else:
        structure = Structure(
            added_by = payload.get('added_by'),
            struct_address = payload.get('struct_address'),
            coordinates = payload.get('lat')+';'+payload.get('lng'),
            x_length = payload.get('x_length'),
            y_length = payload.get('y_length'),
            z_length = payload.get('z_length'),
        )

        db.session.add(structure)
        db.session.commit()

@app.route('/updateCardStatus', methods =['POST'])
@app.post('/changeCardStatus')
@token_required
def change_card_status():
    pass

@app.route('/addCardData', methods=['POST'])
@token_required
def add_card_data():
    pass



@app.route('/deleteStructure', methods =['POST'])
@token_required
def delete_structure():
    pass

@app.route('/deleteUser', methods=['POST'])
def delete_user():
    pass


def create_app():
    with app.app_context():
        db.create_all()
        app.run(debug=True, host='0.0.0.0', port=8080)

if __name__ == '__main__':
    create_app()