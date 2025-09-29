import os
import pytest
from configuration import config

def main():
    print("BACK-PROXY Autotests")
    print("=" * 50)
    print(" Конфигурация из переменных окружения:")
    print(f"  ENV_SWAGGER_PATH: {config.swagger_path}")
    print(f"  ENV_ENDPOINT_HOST: {config.host}")
    print(f"  ENV_TEST_PHONE: {config.test_phone}")
    print(f"  ENV_SKEEP_ENDPOINTS: {config.skip_endpoints}")
    print(f"  ENV_CITYS: {config.cities}")
    print(f"  ENV_PRODUCTS: {config.products}")
    print(f"  ENV_SAVE_FIELD: {config.save_fields}")
    print("=" * 50)
    pytest.main([
        "tests.py",
        "-v",
        "--tb=short",
        "-s"
    ])

if __name__ == "__main__":
    main()