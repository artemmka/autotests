import requests
from configuration import config
from state_manager import state_manager

class Authorization:
    def __init__(self):
        self.base_url = config.host
    
    def authorize(self):
        try:
            phone = config.test_phone
            code = config.test_pin
            response = requests.post(
                f"{self.base_url}/backend-proxy/v1/auth/{phone}/code/{code}/checkCode",
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            if response.status_code == 200:
                data = response.json()
                token = data.get('accessToken')
                refresh_token = data.get('refreshToken')
                if token:
                    state_manager.save_auth_data(token)

                if refresh_token:
                    state_manager.save_auth_data(token,refresh_token)
                return True
            print("Ошибка авторизации")
            return False

        except Exeption:
            print(Exeption)
            return False
    def get_headers(self):
        headers = {
            "Content-Type":"application/json",
            "User-Agent":"BackProxy-Autotests/1.0"
        }

        token = state_manager.get_auth_token()
        if token:
            headers["Authorization"] = f"Bearer {token}"

        return headers
auth = Authorization()