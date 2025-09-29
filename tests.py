import schemathesis
import pytest
import requests
from typing import Dict, Any
from configuration import config
from authorize import auth
from state_manager import state_manager

if config.swagger_path[:4] == 'file':
    schema = schemathesis.openapi.from_path(config.swagger_path.replace('file://',''))
else:
    schema = schemathesis.openapi.from_url(config.swagger_path)

class TestBackProxy:
    def should_skip_endpoint(self, case):
        endpoint_path = case.path
        
        for skip in config.skip_endpoints:
            if skip in endpoint_path:
                return True
        return False
    
    def is_protected_endpoint(self, case):
        protected_paths = ['/auth/','/order/','/cart/','/payment/']
        return any(path in case.path for path in protected_paths)
    
    def inject_test_params(self,case):
        if '{cityId}' in case.path:
            cities = state_manager.get_cities()
            if cities:
                city = cities[0]
                case.path = case.path.replace('{cityId}',city)

        if '{productId}' in case.path:
            products = state_manager.get_products()
            if products:
                product = products[0]
                case.path = case.path.replace('{productId}',product)

        for field in config.save_fields:
            field_value = state_manager.get_field(field)
            if f'{{{field}}}' in case.path:
                case.path = case.path.replace(f'{{{field}}}', str(field_value))
        
        def extract_save_fields(self, response_data: Dict[str, Any]):
            if not isinstance(response_data, dict):
                return
            
            for field in settings.save_fields:
                if field in response_data:
                    state_manager.save_field(field, response_data[field])

        @pytest.fixture(autouse=True)
        def setup_auth(self):
            if not state_manager.get_auth_token():
                auth.authorize()

        @schema.parametrize()
        def test_backproxy_endpoints(self, case):
            if self.should_skip_endpoint(case):
                pytest.skip()
            
            self.inject_test_parameters(case)

            headers = auth.get_headers()
            case.headers.update(headers)

            try:
                response = case.call(
                    base_url=config.host,
                    timeout=10
                )
                print(f"Status: {response.status_code}")

                if response.status_code == 200 and response.content:
                    try:
                        response_data = response.json()
                        self.extract_save_fields(response_data)
                    except:
                        pass
                case.validate_response(response)

                if response.status_code>=500:
                    print(f"{case.method} {case.path} - ошибка на стороне сервера")
            
            except Exception:
                print(f"{case.method} {case.path} - {Exception}")
                s