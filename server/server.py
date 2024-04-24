from flask import (
    Flask,

    request,
    Response,
    
    redirect,
    url_for,

    send_file,

    jsonify,
    make_response
)

# For Requst Responses
from responses import Responses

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
_config = {
    **os.environ,  # override loaded values with environment variables
    **dotenv_values(".env.shared"),  # load shared development variables
    **dotenv_values(".env.local"),  # load sensitive variables
}
app.config['SECRET_KEY'] = _config.get('SECRET_KEY')
app._config = _config

app.config['SQLALCHEMY_DATABASE_URI'] = sa.URL.create(
    _config['DIALECT']+'+'+_config['DRIVER'],
    username=_config['USERNAME'], password=_config['PASSWORD'],
    host=_config['HOST'], port=_config['PORT'],
    database=_config['DB_NAME']
)

del _config

db.init_app(app)
db.app = app

#----------------------------
# General site skeleton.
#----------------------------
@app.get('/')
@app.get('/index')
def index() -> Response:
    return {
        'code': 200,
        'description': 'Welcome to the ATAY Backend/Serverside.'
    }

# For favicon.ico service.
@app.route('/favicon.ico')
def favicon() -> Response:
    return make_response(send_file(os.path.join(
            app.root_path,
            app.static_folder+'/ATAY.png' # or /favicon.ico | i prefer this.
        )),
        200
    )

@app.route('/robots.txt')
def robots_txt() -> Response:
    return send_file(os.path.join(
            app.root_path,
            app.static_folder
        )+'/robots.txt'), 200

#--------------------------
# Middlewares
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

def check_coordinate_limits(lat: str, lng: str) -> bool:
    if not (lat.split(".")[0] <= 90 and lat.split(".")[0] >= -90):
        return False

    if not (lng.split(".")[0] <= 180 and lat.split(".")[0] >= -180):
        return False

    return True

#--------------------------
# Authorization Steps
#--------------------------
@app.route('/login', methods =['POST'])
def login() -> Response:
    '''
        @description: LogIn Route.
    '''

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
            'exp' : datetime.now(UTC) + timedelta(days = 1)
        }, app.config['SECRET_KEY'])

        return make_response(jsonify({'token' : token}), 201)
    # returns 403 if password is wrong
    return make_response(
        'Could not verify!\n',
        403,
        {'WWW-Authenticate' : 'Basic realm ="Wrong Password!"'}
    )

@app.route('/signup', methods =['POST'])
def signup() -> Response:
    '''
        @description: SignUp Route.
    '''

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

#--------------------------

@app.route('/getAllUsers', methods =['GET'])
@app.get('/fetchAllUsers')
@token_required
def get_all_users(session_user: User) -> Response:
    '''
        @description: Route for fetching all Users (admin) stored in DB.
    '''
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


@app.route('/addStructure', methods=['POST'])
@token_required
def add_structure(session_user: User) -> Response:
    payload = request.get_json()
    print(session_user)
    if not payload:
        return make_response(
            'Could not verify!\n',
            401,
            {'WWW-Authenticate' : 'Basic realm ="Structure payload is not properly true!"'}
        )

    payload_must_have_keylist = [
        'struct_address',
        'lat', 'lng',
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
    if (lat, lng) == ('', ''):
        lat, lng = payload.get('lat'), payload.get('lng')
        
    if not check_coordinate_limits(lat, lng):
        return make_response('Latitude and longtitude limits exceeded.', 500)
    
    if "card_count" in payload.keys():
        structure = Structure(
            added_by = session_user.user_id,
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
            added_by = session_user.user_id,
            struct_address = payload.get('struct_address'),
            coordinates = payload.get('lat')+';'+payload.get('lng'),
            x_length = payload.get('x_length'),
            y_length = payload.get('y_length'),
            z_length = payload.get('z_length'),
        )

        db.session.add(structure)
        db.session.commit()
    
    return make_response('Successfully added!', 200)


@app.route('/deleteStructure', methods =['POST'])
@token_required
def delete_structure(session_user: User) -> Response:
    payload = request.get_json()

    if not payload:
        pass

    if (payload.get('struct_id') != None) and (type(payload.get('stuct_id') == int)):
        struct_to_be_deleted = Structure.query.filter_by(
                struct_id=payload.get('struct_id')
        ).first()

        db.session.delete(struct_to_be_deleted)
        db.session.commit()

        return make_response("Successfully deleted Struct with ID: %s\n" % (payload.get('struct_id')),
                200)
    return make_response("Could not delete structure", 401)


@app.route('/deleteUser', methods=['POST'])
@token_required
def delete_user(session: User) -> Response:
    payload = request.get_json()

    if not payload:
        pass
 
    if (payload.get('user_id') != None) and (type(payload.get('user_id') == str)):
        user_to_be_deleted = User.query.filter_by(
            user_id=payload.get('user_id')
        ).first()

        db.session.delete(user_to_be_deleted)
        db.session.commit()

        return make_response("Successfully deleted User with ID: %s\n" % (payload.get('user_id')),
                200)
    return make_response("Could not delete structure", 401)


@app.route('/registerCard', methods=['POST'])
@token_required
def register_card(session_user: User) -> Response:
    return make_response('', 200)

@app.route('/addCardData', methods=['POST'])
@token_required
def add_card_data(session_user: User):
    pass

def create_app():
    with app.app_context():
        db.create_all()
        app.run(debug=True, host='0.0.0.0', port=8080)

if __name__ == '__main__':
    create_app()