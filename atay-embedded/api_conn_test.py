#!/bin/env python3
import requests as req

backend_root = 'http://localhost:8080'

token = ''

try:
    with open('token.txt', 'r') as file:
        token = file.readline()
        if token == '':
            raise ValueError('token.txt is empty!')

except (FileNotFoundError, ValueError) as err:
    token = input('Access Token: ')

    if type(err).__name__ == 'ValueError':
        with open('token.txt', 'w') as file:
            file.write(token)


_req = req.get(f'{backend_root}/fetchAllUsers', headers={
    "x-access-token": token
})

print(_req.json())
#TODO: implement this file when completed. Arduino/PCB part.
