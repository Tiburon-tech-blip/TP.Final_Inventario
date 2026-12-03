import requests
from typing import Dict, List, Optional, Tuple

from frontend.config import API_BASE_URL


def _detail(response: requests.Response, fallback: str) -> str:
    try:
        return response.json().get("detail", fallback)
    except (ValueError, AttributeError):
        return fallback


class ProductService:
    @staticmethod
    def get_all() -> Tuple[Optional[List[Dict]], Optional[str]]:
        try:
            response = requests.get(f"{API_BASE_URL}/", timeout=5)
            if response.status_code == 200:
                return response.json(), None
            return None, _detail(response, "No se pudo obtener la lista de productos")
        except requests.exceptions.RequestException as exc:
            return None, f"Sin conexión con el servidor: {exc}"

    @staticmethod
    def search_by_name(name: str) -> Tuple[Optional[List[Dict]], Optional[str]]:
        try:
            response = requests.get(
                f"{API_BASE_URL}/search",
                params={"name": name.strip()},
                timeout=5,
            )
            if response.status_code == 200:
                return response.json(), None
            return None, _detail(response, "Error buscando productos")
        except requests.exceptions.RequestException as exc:
            return None, f"Error de red: {exc}"

    @staticmethod
    def get_by_id(product_id: int) -> Tuple[Optional[Dict], Optional[str]]:
        """Obtiene precio y stock actualizados justo antes de agregar al carrito."""
        try:
            response = requests.get(f"{API_BASE_URL}/{product_id}", timeout=5)
            if response.status_code == 200:
                return response.json(), None
            return None, _detail(response, "El producto ya no está disponible")
        except requests.exceptions.RequestException as exc:
            return None, f"Error de red: {exc}"

    @staticmethod
    def create(name: str, price: float, stock: int) -> Tuple[Optional[Dict], Optional[str]]:
        try:
            response = requests.post(
                f"{API_BASE_URL}/",
                json={"name": name, "price": price, "stock": stock},
                timeout=5,
            )
            if response.status_code == 201:
                return response.json(), None
            return None, _detail(response, "No se pudo crear el producto")
        except requests.exceptions.RequestException as exc:
            return None, f"Error de red: {exc}"

    @staticmethod
    def update(product_id: int, name: str, price: float, stock: int) -> Tuple[Optional[Dict], Optional[str]]:
        try:
            response = requests.put(
                f"{API_BASE_URL}/{product_id}",
                json={"name": name, "price": price, "stock": stock},
                timeout=5,
            )
            if response.status_code == 200:
                return response.json(), None
            return None, _detail(response, "No se pudo actualizar el producto")
        except requests.exceptions.RequestException as exc:
            return None, f"Error de red: {exc}"

    @staticmethod
    def delete(product_id: int) -> Tuple[bool, Optional[str]]:
        try:
            response = requests.delete(f"{API_BASE_URL}/{product_id}", timeout=5)
            if response.status_code == 200:
                return True, None
            return False, _detail(response, "No se pudo eliminar el producto")
        except requests.exceptions.RequestException as exc:
            return False, f"Error de red: {exc}"
