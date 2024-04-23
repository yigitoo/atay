#!/bin/env python3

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