from typing import Any, Dict
from time import time as get_timestamp

# DB Configuration
from .config import Config

# DB Models
from .model.user import User
from .model.struct import Structure

# DATABASE MANAGEMENT SYSTEM
class DBMS:
    def __init__(self, config: dict = None):
        if config is None:
            self.config = Config().GetDBConfig()
        else:
            self.config = config

    def login(username: str = None, password: str = None) -> dict:
        result = None

        #TODO: create a find sql query.

        if result not in [None, False]: return result

    def get_user_by_id(user_id: str) -> User:
        _user = None
        #TODO: create a find sql query and return user from db.
        return _user

    def add_structure(self, _data: dict) -> int:
        error = 0

        #TODO: implement here via db.

        if error != 0:
            return -1
        else:
            return 0

    def find_structure(self, _id: str) -> dict:
        #TODO: implement here via db.
        return {}

    AddStructure = add_structure
    FindStructure = find_structure

    def create_user(self, user: dict = None):
        error = 0
        if error != 0:
            return -1
        else:
            return 0

    def create_complaint(self, user_id, struct_id):
        complaint_epoch = round(get_timestamp())
        #TODO: check complaint and insert into database.
        pass

    def delete_user(self, user: dict = None):
        #TODO: check user and delete from database.
        pass

    def delete_structures(self, struct: dict = None):
        #TODO: check struct and delete from database.
        pass

    def delete_complaint(self, complaint_id):
        #TODO: check complaint and delete from database.
        pass
