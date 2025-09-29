from typing import Dict, Any, List
from configuration import config

class StateManager:
    def __init__(self):
        self.__state: Dict[str, Any] = {}
        self.__auth_data: Dict[str, Any] = {}

    def save_auth_data(self, token: str, refresh_token:str = None):
        self.__auth_data['token'] = token
        if refresh_token:
            self.__auth_data['refresh_token'] = refresh_token

    def get_auth_token(self):
        return self.__auth_data.get('token')

    def save_field(self, field_name: str, value: Any):
        if field_name in config.save_fields:
            self.__state[field_name] = value
    
    def get_field(self,field_name):
        return self.__state.get(field_name)
    
    def get_cities(self):
        return config.cities

    def get_products(self):
        return config.products

state_manager = StateManager()