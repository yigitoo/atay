import uuid


def create_dotenv_file():
    """
         @description: This function prompts the user to enter database credentials and
          creates a .env file with the provided information.

         Example:
         create_dotenv_file()
     """
    print('Enter the database credentials')

    host = input('Host: ')
    port = input('Port: ')
    username = input('Username: ')
    password = input('Password: ')
    database = input('Database: ')
    driver = input('Driver: ')
    db_name = input('Database Name: ')

    dotenv_content = \
        f'''
#DB_CREDENTIALS
HOST={host}
PORT={port}
USERNAME={username}
PASSWORD={password}
DRIVER={driver}
DIALECT={database}
DB_NAME={db_name}
USERS_TABLE=users
STRUCTURES_TABLE=structures
CARD_DATASETS_TABLE=card_datasets
CARD_STATUSES_TABLE=card_statuses
SECRET_KEY={str(uuid.uuid4())}
    '''.strip()
    print(dotenv_content)


def create_dotenv_file_default():
    return f"""
#DB_CREDENTIALS
HOST=localhost
PORT=3306
USERNAME=root
PASSWORD=your-password
DRIVER=pymysql
DIALECT=mysql
DB_NAME=atay
USERS_TABLE=users
STRUCTURES_TABLE=structures
CARD_DATASETS_TABLE=card_datasets
CARD_STATUSES_TABLE=card_statuses
SECRET_KEY={str(uuid.uuid4())}
    """.strip()


if __name__ == '__main__':
    result = create_dotenv_file_default()
    print(result)
    _path = input('Custom path for save .env file: ')
    with open(_path + '.env', 'w') as file:
        file.write(result)
