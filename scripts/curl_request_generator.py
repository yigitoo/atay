#!/bin/env python3

def create_curl_request():
    '''
        @description: To create cURL query. (we are genearating queries to testing API endpoints)
    '''
    is_token_required = input('Is token required?: ')
    token = input('Token: ') if is_token_required.lower() in ['y', 'yes'] else ''
    path = input('URL: ')
    method = (input('Method: ')).lower()
    payload = input('Payload: ') if method == 'post' else ''

    if token != '':
        token = " -H 'x-access-token: %s'" % (token)

    if method not in ['get', 'post', 'delete', 'put', 'options']:
        print('Error: method not allowed %s' % (method))
    else:
        method = method.upper()

    if path[0] == "/":
        path = path[1:] # to use like URL: /path

    if method == 'POST':
        payload = " -H 'Content-Type: application/json' -d '%s'" % (payload)

    print(
        "\nYour result is:\n"+
        "curl%s%s -X %s http://localhost:8080/%s" % (token, payload, method, path)
    )

'''
***
!DEPRECATED!
Signup:
curl -H 'Content-Type: application/json' -d '{"email": "yigit@mail", "password": "0412", "name": "Yiğit GÜMÜŞ"}' -X POST http://localhost:8080/signup
***

Login:
curl -H 'Content-Type: application/json' -d '{"email": "yigit@mail", "password": "0412"}' -X POST http://localhost:8080/login

DeleteStructure:
curl -H 'x-access-token: TOKEN' -X {"struct_id": 1} http://localhost:8080/deleteStructure

AddStructure:
curl -H 'x-access-token: TOKEN' -H 'Content-Type: application/json' -d '{"struct_address": "Çeştepe", "lat": "14.123", "lng": "153.321", "x_length": 10, "y_length": 10, "z_length": 10}' -X POST http://localhost:8080/addStructure

DeleteUser
'''

try:
    create_curl_request()
except KeyboardInterrupt:
    print() ; exit()
