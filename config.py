class Config:
    SECRET_KEY  ='ANDRES_Y_LA_GORDA_FOREVER'
    DEBUG       =True

class DevelopmentConfig(Config):
    MYSQL_HOST      = 'localhost'
    MYSQL_USER      = 'root'
    MYSQL_PASSWORD  = 'mysql'
    MYSQL_DB        = 'jarrito_hats'


config = {
    'development':DevelopmentConfig
}