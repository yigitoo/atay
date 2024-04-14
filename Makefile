all: default

default: frontend

backend:
	cd server
	python3 server.py

frontend:
	cd website
	bun dev

frontend-install:
	cd website
	npm install

backend-install:
	cd server
	pip3 install -r requirements.txt

.PHONY: all default backend frontend backend-install frontend-install
