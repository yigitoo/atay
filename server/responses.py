from flask import (
    make_response,
    Response,
    jsonify
)
from typing import Any


class Responses:
    @staticmethod
    def ok(msg: str | dict[str, Any]) -> Response:
        return make_response(
            jsonify({
                "status": 'OK!',
                "msg": msg
            }),
            200
        )

    @staticmethod
    def internal_server_err(msg: str) -> Response:
        return make_response(
            jsonify({
                "status": 'Internal Server Error!',
                "msg": msg
            }),
            500
        )

    @staticmethod
    def OK(msg: str) -> Response:
        return Response.ok(msg)

    @staticmethod
    def iserr(msg: str) -> Response:
        """
            @description: shortcut for internal server error.
        """
        return Responses.internal_server_err(msg)

    @staticmethod
    def service_unavailable(msg: str) -> Response:
        return make_response(
            jsonify({
                "status": 'Service Unavailable!',
                "msg": msg
            }),
            500
        )

    @staticmethod
    def already_exist(msg: str) -> Response:
        return make_response(
            jsonify({
                "status": 'Already Exist!',
                "msg": msg
            }),
            202
        )

    @staticmethod
    def unauthorized(msg: str) -> Response:
        return make_response(
            jsonify({
                "status": 'Unauthorized!',
                "msg": msg
            }),
            401
        )

    @staticmethod
    def not_found(msg: str) -> Response:
        return make_response(
            jsonify({
                "status": 'Not Found!',
                "msg": msg
            }),
            404
        )

    @staticmethod
    def forbidden(msg: str) -> Response:
        return make_response(
            jsonify({
                "status": 'Forbidden!',
                "msg": msg
            }),
            403
        )

    @staticmethod
    def token_expired() -> Response:
        return make_response(
            jsonify({
                "status": 'TOKEN_EXPIRED',
                "msg": "Your token is expired!"
            }), 410
        )
