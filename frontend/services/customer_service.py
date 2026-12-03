import requests
from typing import Dict, List, Optional, Tuple

API_CUSTOMERS_URL = "http://127.0.0.1:8000/customers"


def _detail(response: requests.Response, fallback: str) -> str:
    try:
        return response.json().get("detail", fallback)
    except (ValueError, AttributeError):
        return fallback


class CustomerService:
    @staticmethod
    def get_all() -> Tuple[Optional[List[Dict]], Optional[str]]:
        try:
            response = requests.get(f"{API_CUSTOMERS_URL}/", timeout=5)
            if response.status_code == 200:
                return response.json(), None
            return None, _detail(response, "Error cargando clientes")
        except requests.exceptions.RequestException as exc:
            return None, f"Error de red: {exc}"

    @staticmethod
    def search_by_email(email: str) -> Tuple[Optional[Dict], Optional[str]]:
        try:
            response = requests.get(
                f"{API_CUSTOMERS_URL}/search",
                params={"email": email.strip()},
                timeout=5,
            )
            if response.status_code == 200:
                return response.json(), None
            return None, _detail(response, "No se pudo encontrar el cliente.")
        except requests.exceptions.RequestException as exc:
            return None, f"Error de red: {exc}"

    @staticmethod
    def create(name: str, email: str, phone: str) -> Tuple[Optional[Dict], Optional[str]]:
        try:
            response = requests.post(
                f"{API_CUSTOMERS_URL}/",
                json={"name": name, "email": email, "phone": phone},
                timeout=5,
            )
            if response.status_code == 201:
                return response.json(), None
            return None, _detail(response, "Error creando cliente")
        except requests.exceptions.RequestException as exc:
            return None, f"Error de red: {exc}"

    @staticmethod
    def delete(customer_id: int) -> Tuple[bool, Optional[str]]:
        try:
            response = requests.delete(f"{API_CUSTOMERS_URL}/{customer_id}", timeout=5)
            if response.status_code == 200:
                return True, None
            return False, _detail(response, "No se puede eliminar")
        except requests.exceptions.RequestException as exc:
            return False, f"Error de red: {exc}"
