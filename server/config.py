from dotenv import dotenv_values
import os

from typing import Any

class Config:
    def __init__(self, config = None):
        if config is not None:
            self.config = config
        else:
            _dotenv_cfg = {
                **dotenv_values(".env"),  # load shared development variables
                **dotenv_values(".env.local"),  # load sensitive variables
                **os.environ,  # override loaded values with environment variables
            }
            self.config = {
            "HOST": _dotenv_cfg.get('HOST'),
            "PORT": _dotenv_cfg.get('PORT'),
            "GEO_LOCATION_API_KEY": _dotenv_cfg.get('GEO_API_KEY')
                if _dotenv_cfg.get('GEO_API_KEY') != None else 'test_key',

            "DB_URL": _dotenv_cfg.get('DB_URL'),
            "DB_USER": _dotenv_cfg.get('DB_USER'),
            "DB_PASSWORD": _dotenv_cfg.get('DB_PASSWORD'),
            "DB_TABLE_USERS": "users",
            "DB_TABLE_STRUCTURES": "structures",
            "DB_TABLE_COMPLAINTS": "complaints",
            "DB_TABLE_LOGS": "logs",
        }

    def get_db_config(self) -> dict:
        return {
            "DB_URL": self.config["DB_URL"],
            "DB_USER": self.config["DB_USER"],
            "DB_PASSWORD": self.config["DB_PASSWORD"],
            "DB_TABLE_USERS": self.config["DB_TABLE_USERS"],
            "DB_TABLE_STRUCTURES": self.config["DB_TABLE_STRUCTURES"],
            "DB_TABLE_COMPLAINTS": self.config["DB_TABLE_COMPLAINTS"],
            "DB_TABLE_LOGS": self.config["DB_TABLE_LOGS"]
        }

    GetDBConfig = get_db_config

    def set(self, key, value) -> int:
        if (key is None) or (self.config.get(key) is None):
            return -1
        else:
            self.config[key] = value if value is not None else self.config[key]
            return 0

    def get(self, key) -> Any: return self.config.get(key)
    def get_port(self): return self.config.get('PORT')
    def get_host(self): return self.config.get('HOST')


# Some tests
if __name__ == '__main__':
    from pprint import pprint
    cfg = Config.default()
    cfg2 = Config()
    cfg2.set('port', 123)
    pprint(cfg.config)
    pprint(cfg2.config)
    pprint(cfg2.get_port())
