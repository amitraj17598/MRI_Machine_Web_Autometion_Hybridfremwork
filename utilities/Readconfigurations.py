import configparser
import os

config = configparser.RawConfigParser()
# config.ini ka sahi path
config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "Configurations", "config.ini"))
config.read(config_path)

class ReadConfig:
    @staticmethod
    def get_url():
        return config.get('common info', 'BASE_URL')

    @staticmethod
    def get_username():
        return config.get('common info', 'USERNAME')

    @staticmethod
    def get_password():
        return config.get('common info', 'PASSWORD')

