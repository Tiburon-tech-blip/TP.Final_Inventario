import sqlite3
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.database import get_db_connection
from app.models.customer import CustomerModel
from app.views import CustomerCreate, CustomerResponse

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.get("/search", response_model=CustomerResponse)
def search_customer(
    email: str = Query(..., min_length=3, max_length=150),
    db: sqlite3.Connection = Depends(get_db_connection),
):
    """Busca un cliente por coincidencia exacta de email."""
    email = email.strip()
    if not email:
        raise HTTPException(status_code=400, detail="Ingresá un email para buscar.")

    matches = CustomerModel.get_by_email(db, email)
    if not matches:
        raise HTTPException(status_code=404, detail="No existe un cliente con ese email.")
    if len(matches) > 1:
        raise HTTPException(
            status_code=409,
            detail="Hay más de un cliente registrado con ese email. Corregí los datos duplicados.",
        )
    return dict(matches[0])


@router.get("/", response_model=List[CustomerResponse])
def get_customers(db: sqlite3.Connection = Depends(get_db_connection)):
    return [dict(row) for row in CustomerModel.get_all(db)]


@router.post("/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(data: CustomerCreate, db: sqlite3.Connection = Depends(get_db_connection)):
    try:
        customer_id = CustomerModel.create(db, data.name, data.email, data.phone)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc))
    return {**data.model_dump(), "id": customer_id}


@router.delete("/{customer_id}")
def delete_customer(customer_id: int, db: sqlite3.Connection = Depends(get_db_connection)):
    try:
        deleted = CustomerModel.delete(db, customer_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Cliente no encontrado")
        return {"detail": "Cliente eliminado"}
    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="No se puede eliminar un cliente con una venta asociada",
        )
