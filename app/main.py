import requests
import yaml


def fetch(url: str) -> int:
    return requests.get(url, timeout=5).status_code


def load_config(text: str) -> dict:
    return yaml.safe_load(text)


if __name__ == "__main__":
    print(load_config("name: test"))
