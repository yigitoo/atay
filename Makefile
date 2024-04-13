all: default

default:
	python main.py

i: install

install:
	pip3 install -r requirements.txt

.PHONY: all default i install
