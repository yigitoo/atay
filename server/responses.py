from flask import (
    make_response,
    Response
)

class Responses:

    @staticmethod
    def could_not_verify() -> Response:
        return make_response()
    @staticmethod
    def authorization_failed() -> Response:
        return make_response()

    @staticmethod
    def page_not_found() -> Response:
        return make_response()

    @staticmethod
    def not_specified() -> Response:
        return make_response()

    #...
    #@TODO: Implement that class with some another methods too!
