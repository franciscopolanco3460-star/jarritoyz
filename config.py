class Config:
    SECRET_KEY  ='ANDREYLAGORDAFOREVER'
    DEBUG       =True

class DevelopmentConfig(Config):
    MYSQL_HOST      = 'localhost'
    MYSQL_USER      = 'root'
    MYSQL_PASSWORD  = 'mysql'
    MYSQL_DB        = 'jarrito_hats'

class MailConfig(Config):   
    MAIL_SERVER    = 'smtp.gmail.com'
    MAIL_PORT      = 587
    MAIL_USE_TLS   = True
    MAIL_USERNAME  = 'francisco.polacno3460@alumnos.udg.mx'
    MAIL_PASSWORD  = 'ahdk spmj qacs ggij'
    MAIL_DEFAULT_SENDER = 'francisco.polanco3460@alumnos.udg.mx'
    MAIL_ASCII_ATTACHMENTS = True

config = {
    'development':DevelopmentConfig,
    'mail':MailConfig
}


