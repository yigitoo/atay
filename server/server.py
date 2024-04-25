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
from responses import Responses as res

# For Database Clients
from database import (
    db,
    User,
    Structure,
    Card,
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

# For functions that helps do develop faster
from utils import (
    float_list,
    ConvertError,
    setup_logger
)

from mylogger import logger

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

setup_logger()
logger.info('DB Connection initialize')
db.init_app(app)
db.app = app

#----------------------------
# General site skeleton.
#----------------------------
@app.get('/')
@app.get('/index')
def index() -> Response:
    logger.info('GET / ')
    return res.ok(
        'Welcome to the ATAY Backend/Serverside.'
    )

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

@app.errorhandler(404)
def not_found() -> Response:
    logger.critical('Page not found')
    return res.not_found('Page not found in this API.')


#--------------------------
# Middlewares
#--------------------------
# decorator for verifying the JWT
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        if 'x-access-token' in request.headers:
            token = request.headers['x-access-token']
        
        if not token:
            logger.critical('Token validation error')
            return res.forbidden('This page is not for you.')

        try:
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
        except jwt.exceptions.ExpiredSignatureError:
            logger.critical('Token expired')
            return res.token_expired()

        current_user = User.query.filter_by(
            user_id = data['user_id']
        ).first()

        if not current_user:
            logger.error(
                'User not found with id of %s' % data['user_id']
            )

            return res.unauthorized(
                'User not found with id of %s' % data['user_id']
            )

        # returns the current logged in users context to the routes
        return  f(current_user, *args, **kwargs)

    return decorated

def token_required_card(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        if 'x-access-token' in request.headers:
            token = request.headers['x-access-token']
        
        if not token:
            logger.critical('Card token validation error.')
            return res.forbidden('This page is not for you.')

        # decoding the payload to fetch the stored details
        try:
            data = jwt.decode(
                token, app.config['SECRET_KEY'],
                algorithms=['HS256']
            )

        except jwt.exceptions.ExpiredSignatureError:
            logger.critical('Card Token Expired.')
            return res.token_expired()

        current_card = Card.query.filter_by(
            struct_id = data.get('struct_id'),
            card_id = data.get('card_id')
        ).first()

        if not current_card:
            log.error(
                'Card not found! %d@%d' % (
                    data.get('card_id'), data.get('struct_id')
                )
            )

            return res.not_found(
                'Card not found! (Error in Tokenization of cards)'
            )

        # returns the current logged in users context to the routes
        return  f(current_card, *args, **kwargs)

    return decorated

def check_coordinate_limits(lat: str, lng: str) -> bool:
    lat, lng = float(lat), float(lng)

    if not (lat <= 90 and lat >= -90):
        return False

    if not (lng <= 180 and lng >= -180):
        return False

    return True

def check_card_limit(struct_id: int, card_id: int) -> bool:
    try:
        struct_id, card_id = int(struct_id), int(card_id)

        structure = Structure.query.filter_by(
            struct_id = struct_id
        ).first()

        if not structure:
            return False

        _limit = structure.card_count

        del structure

        if _limit < struct_id:
            return False
        
        return True
    except ValueError:
        logger.error('/registerCard: CONVERT ERROR IN STRUCT_ID OR CARD_ID')
        print(
            'ERROR!!!: CONVERT ERROR IN STRUCT_ID OR CARD_ID'
        )
        return False

#--------------------------
# Authorization Steps
#--------------------------
@app.route('/login', methods =['POST'])
def login() -> Response:
    '''
        @description: LogIn Route.
    '''

    # creates dictionary of json data
    auth = request.get_json()

    if not auth or not auth.get('email') or not auth.get('password'):
        # returns 401 if any email or / and password is missing
        logger.info('/login: Credentials error.')
        return res.unauthorized('Please give me the Email and Password properly.')

    user = User.query.filter_by(
            email = auth.get('email')
    ).first()

    if not user:
        # returns 401 if user does not exist
        logger.info('/login: User does not exist')
        return res.unauthorized(
            'User does not exists!'
        )

    if check_password_hash(user.password, auth.get('password')):
        # generates the JWT Token
        token = jwt.encode({
            'user_id': user.user_id,
            'exp' : datetime.now(UTC) + timedelta(days = 1)
        }, app.config['SECRET_KEY'])

        return make_response(jsonify({'token' : token}), 201)
    # returns 403 if password is wrong
    logger.info('/login: Wrong password credential.')
    return res.unauthorized('Wrong password')

@app.route('/signup', methods =['POST'])
def signup() -> Response:
    '''
        @description: SignUp Route.
    '''

    # creates a dictionary of the json data
    data = request.get_json()

    # gets name, email and password
    name, email = data.get('name'), data.get('email')
    password = data.get('password')

    # checking for existing user
    user = User.query.filter_by(
        email = email
    ).first()
    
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

        logger.info('/signup: A new admin was added to the system. User: ' +
            '%s | %s ' % (name, email)
        )
        return res.ok('Successfully registered.')
    else:
        # returns 202 if user already exists
        logger.info('/signup: User already exists. Mail: %s .' % email)
        return res.already_exist('User already exists. Please Log in.')

@app.route('/registerCard', methods =['POST'])
@token_required
def register_card(session_user: User) -> Response:
    '''
        @description: Creating login tokens for PCB Cards and register them to DB.
        
    '''
    # creates dictionary of json data
    auth = request.get_json()

    expiration_days = auth.get('exp') if auth.get('exp') else 730 # default is 730 days

    if not auth or not auth.get('struct_id') or not auth.get('card_id'):
        # returns 401 if any struct or card id is missing
        logger.info('/registerCard: Please specifiy struct and card id!')
        return res.unauthorized(
            'Please specifiy struct and card id!',
        )

    if not auth.get('x_coordinate') or not auth.get('y_coordinate') or not auth.get('z_coordinate'):
        logger.info('/registerCard: Please specifiy XYZ Coordinates!')
        return res.unauthorized(
            'Please specifiy XYZ Coordinates!',
        )


    card = Card.query.filter_by(
        struct_id = auth.get('struct_id'),
        card_id = auth.get('card_id')
    ).first()

    if not card:
        if check_card_limit(auth.get('struct_id'), auth.get('card_id')):
            new_card = Card(
                struct_id = auth.get('struct_id'),
                card_id = auth.get('card_id'),
                x_coordinate = auth.get('x_coordinate'),
                y_coordinate = auth.get('y_coordinate'),
                z_coordinate = auth.get('z_coordinate'),
                expires_in = datetime.now(UTC) + timedelta(days=expiration_days)
            )

            db.session.add(new_card)
            db.session.commit()
            

            token = jwt.encode({
                'struct_id': auth.get('struct_id'),
                'card_id': auth.get('card_id'),
                'exp' : datetime.now(UTC) + timedelta(days=expiration_days)
            }, app.config['SECRET_KEY'])

            return res.ok({
                "result": 'Card is added to system infrastructure!',
                "struct_id": auth.get('struct_id'),
                "card_id": auth.get('card_id'),
                "card_token": token,
                "expires_in": expiration_days
            })


        logger.error(
            '/registerCard: '+
            'CardID limits exceeded! Your card_id req: %d' % (auth.get('card_id'))
        )

        return res.internal_server_err(
            'CardID limits exceeded! Your card_id req: %d' % (auth.get('card_id'))
        )

    logger.info('/registerCard: Card already exists.')
    return res.already_exist('Card is already exists.')

@app.route('/postponeDeadlineOfCard', methods=['POST'])
@token_required
def postpone_to_expiration_deadline_of_card(session_user: User) -> Response:
    '''
        @description: Postpone to expiration deadline of JWT tokens
        and generate new one.
    '''
    
    payload = request.get_json()

    if not payload or not (
        payload.get('delay') or not payload.get('struct_id') or not payload.get('card_id')
    ):
        logger.info('/postponeDeadlineOfCard: Unsatisfacted information providing.')
        res.internal_server_err(
            'Please give me the delay with struct and card id properly.'
        )

    delay = payload.get('delay')
    struct_id = payload.get('struct_id')
    card_id = payload.get('card_id')
    
    card = Card.query.filter_by(
        struct_id = struct_id,
        card_id = card_id
    ).first()

    if not card:
        logger.critical('/postponeDeadlineOfCard: Card not found.')
        return res.not_found('Card not found!')

    _old_expire_date = card.expires_in
    _new_expire_date = _old_expire_date + timedelta(delay) 
    card.expires_in = _new_expire_date
    
    db.session.commit()

    logger.info(
        '/postponeDeadlineOfCard: '+
        'Token Expiration Deadline of %d@%d delayed from %s to %s.'
        % (card.card_id, card.struct_id, _old_expire_date, _new_expire_date)
    )

    return res.ok(
        'Token Expiration Deadline of delayed %d@%d from %s to %s.'
        % (card.card_id, card.struct_id, _old_expire_date, _new_expire_date)
    )

#--------------------------

@app.route('/getAllUsers', methods=['GET'])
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

    logger.info('/fetchAllUsers: succesfull.')
    return res.ok({'users': output})


@app.route('/addStructure', methods=['POST'])
@token_required
def add_structure(session_user: User) -> Response:
    '''
        @description: We are using this method for adding new structures
        to our system. (ATAY)
    '''
    payload = request.get_json()
    print(session_user)
    if not payload:
        logger.error(
            "/addStructure: Structure payload is not properly true!"
        )

        return res.internal_server_err(
                "Structure payload is not properly true!"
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
                logger.error(
                    '/addStructure: '+
                    'We could not add structure for insufficient or incorrect JSON keys!'
                )

                return res.internal_server_err(
                    'We could not add structure for insufficient or incorrect JSON keys!'
                )

    if (lat, lng) == ('', ''):
        lat, lng = payload.get('lat'), payload.get('lng')
        
    if not check_coordinate_limits(lat, lng):

        logger.error('/addStructure: Latitude and longtitude limits exceeded.')
        return res.internal_server_err(
            'Latitude and longtitude limits exceeded.'
        )
    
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
    
    logger.info('/addStructure: Successfully added with ID:%d!' % (structure.struct_id))
    return res.ok('Successfully added with ID:%d!' % (structure.struct_id))


@app.route('/deleteStructure', methods =['POST'])
@token_required
def delete_structure(session_user: User) -> Response:
    '''
        @description: This method is for deleting retired structures.
    '''

    payload = request.get_json()

    if not payload:
        pass

    if (payload.get('struct_id') != None) and (type(payload.get('stuct_id') == int)):
        struct_to_be_deleted = Structure.query.filter_by(
            struct_id=payload.get('struct_id')
        ).first()

        try:            
            db.session.delete(struct_to_be_deleted)
            db.session.commit()
        except sa.orm.exc.UnmappedInstanceError:
            logger.info('/deleteStructure: This struct is already deleted or not created.')
            return res.internal_server_err('This struct is already deleted or not created.')


        logger.info(
            "/deleteStructure: Successfully deleted Struct with ID: %s"
            % (payload.get('struct_id'))
        )
        return res.ok(
            "Successfully deleted Struct with ID: %s" % (payload.get('struct_id'))
        )

    logger.error('/deleteStructure: Could not delete structure.')
    return res.internal_server_err("Could not delete structure")


@app.route('/deleteUser', methods=['POST'])
@token_required
def delete_user(session: User) -> Response:
    '''
        @description: This method is deleting old admins.
    '''

    payload = request.get_json()

    if not payload:
        pass
 
    if (payload.get('user_id') != None) and (type(payload.get('user_id') == str)):
        user_to_be_deleted = User.query.filter_by(
            user_id=payload.get('user_id')
        ).first()

        try:            
            db.session.delete(user_to_be_deleted)
            db.session.commit()
        except sa.orm.exc.UnmappedInstanceError:
            logger.info('/deleteUser: This user is already deleted or not created.')
            return res.internal_server_err('This user is already deleted or not created.')

        logger.info(
            "/deleteUser: Successfully deleted User with ID: %s" % (payload.get('user_id'))
        )

        return res.ok(
            "Successfully deleted User with ID: %s" % (payload.get('user_id'))
        )

    logger.error(
        "/deleteUser: Could not delete user because of inappropriate JSON payload."
    )

    return res.internal_server_err(
        "Could not delete user because of inappropriate JSON payload."
    )


@app.route('/addCardData', methods=['POST'])
@app.post('/insertCardData')
@token_required_card
def add_card_data(session_card: Card):
    '''
        @description: We are using this method for insert gyro and acceleration datas.
        We are use them after in AI model.
    '''
    
    payload = request.get_json()

    if not payload:
        logger.critical('/insertCardData: You must send data via JSON')
        return res.internal_server_err('You must send data via JSON')

    struct_id = payload.get('struct_id')
    card_id = payload.get('card_id')

    card = Card.query.filter_by(
        struct_id = struct_id,
        card_id = card_id
    ).first()

    if not card:
        logger.error('/insertCardData: Card not found!')
        res.iserr('Card not found!')

    gyro = payload.get('gyro').split(';')
    acceleration = payload.get('accel').split(';')

    try:
        gyro = float_list(gyro)
        acceleration = float_list(acceleration)
    except ConvertError:
        logger.error('/insertCardData: Gyro / Acceleration data is not supplied properly. (Look at the datatypes)')
        res.iserr('Gyro / Acceleration data is not supplied properly. (Look at the datatypes)')
    

    card_data = CardDataset(
        struct_id = struct_id,
        card_id = card_id,
        
        gyro_x = gyro[0],
        gyro_y = gyro[1],
        gyro_z = gyro[2],

        accel_x = acceleration[0],
        accel_y = acceleration[1],
        accel_z = acceleration[2],

        upload_time = datetime.now(UTC)
    )

    db.session.add(card_data)
    db.session.commit()

    logger.info('/insertCardData: CardData added to DB with CardDataset')
    logger.debug(f'{struct_id}|{card_id}|{gyro}|{accel}')
    return res.ok('CardData added to DB with CardDataset')

#--------------------------

def create_app():
    '''
        @description: The main method of serverside.
    '''

    with app.app_context():
        db.create_all()
        app.run(debug=True, host='0.0.0.0', port=8080)

if __name__ == '__main__':
    create_app()