import os

class Config:
    def __init__(self):
        self.swagger_path = os.getenv('ENV_SWAGGER_PATH', 'file://./swagger.json')
        self.test_phone = os.getenv('ENV_TEST_PHONE', '79000000001')
        self.test_pin = os.getenv('ENV_TEST_PIN', '0000')
        self.host = os.getenv('ENV_ENDPOINT_HOST', 'https://ykjrg.wiremockapi.cloud/')
        self.skip_endpoints = self.__get_skip_endpoints()
        self.cities = self.__get_cities()
        self.products = self.__get_products()
        self.save_fields = self.__parse_save_fields()
        self.__validate_required()

    def __get_skip_endpoints(self):
        skip_env = os.getenv('ENV_SKEEP_ENDPOINTS')
        default_skip = [
            '/backend-proxy/v1/auth/contactcenter',
            '/backendproxy/v1/auth/contactcenter/grand/phone/{phone}'
        ]
        
        if skip_env:
            return [endpoint.strip() for endpoint in skip_env.split(',')]
        return default_skip

    def __get_cities(self):
        cities = os.getenv('ENV_CITYS')
        default_cities = [
            '34',
            '169'
        ]
        if cities:
            return [city.strip() for city in cities.split(',')]
        return default_cities

    def __get_products(self):
        products = os.getenv('ENV_PRODUCTS')
        default_products = [
            '317216',
            '184210'
        ]
        if products:
            return [product.strip() for product in products.split(',')]
        return default_products

    def __parse_save_fields(self):
        fields = os.getenv('ENV_SAVE_FIELD')
        default_fields = [
            'phone',
            'cityId'
        ]
        if fields:
            return(field.strip() for field in fields.split(','))
        return default_fields

    def __validate_required(self):
        if not self.host:
            raise ValueError("ENV_ENDPOINT_HOST не введена")
config = Config()