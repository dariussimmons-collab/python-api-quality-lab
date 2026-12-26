import os

class Config:
    TESTING = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    ENV_NAME = 'development'

class TestingConfig(Config):
    ENV_NAME = 'testing'
    TESTING = True

configs = {'development': DevelopmentConfig, 'testing': TestingConfig}
