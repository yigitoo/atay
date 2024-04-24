from flask import (
    make_response
)

class Error:

    @staticmethod
    def could_not_verify():
        pass

    @staticmethod
    def authorization_failed():
        pass

    @staticmethod
    def page_not_found():
        pass

    @staticmethod
    def not_specified():
        pass

    #...
    #@TODO: Implement that class
