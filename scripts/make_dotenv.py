import uuid

generate_secret_key = lambda: str(uuid.uuid4())

db_type = input('What is your database? (mysql/pssql): ')
host = input('DB Host?: ')
port = input('DB Port?: ')
username = input('DB username?: ')
passwd = input('DB password?: ')

dotenv_content = \
f'''

'''