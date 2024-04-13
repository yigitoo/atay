from server.config import Config
import wsgi

cfg_class = Config()
cfg = cfg_class.GetDBConfig()
del cfg_class

wsgi.app.run(
    host= cfg.get('HOST'),
    port=cfg.get('PORT')
)
