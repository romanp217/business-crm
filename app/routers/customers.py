from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.models.database import get_db
from app.models.invoice import Invoice
from app.schemas.customer import CustomerCreate, CustomerRead, CustomerUpdate
from app.schemas.invoice import InvoiceRead

router = APIRouter(prefix="/customers", tags=["customers"])


def _get_or_404(db: Session, customer_id: int) -> Customer:
    customer = db.get(Customer, customer_id)
    if customer is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    return customer


def _ensure_email_free(db: Session, email: str, exclude_id: int | None = None) -> None:
    query = db.query(Customer).filter(Customer.email == email)
    if exclude_id is not None:
        query = query.filter(Customer.id != exclude_id)
    if query.first() is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")


@router.get("", response_model=list[CustomerRead])
def list_customers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(Customer).order_by(Customer.id).offset(skip).limit(limit).all()


@router.post("", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
def create_customer(payload: CustomerCreate, db: Session = Depends(get_db)):
    _ensure_email_free(db, payload.email)
    customer = Customer(**payload.model_dump())
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


@router.get("/{customer_id}", response_model=CustomerRead)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    return _get_or_404(db, customer_id)


@router.patch("/{customer_id}", response_model=CustomerRead)
def update_customer(customer_id: int, payload: CustomerUpdate, db: Session = Depends(get_db)):
    customer = _get_or_404(db, customer_id)
    changes = payload.model_dump(exclude_unset=True)
    if "email" in changes:
        _ensure_email_free(db, changes["email"], exclude_id=customer_id)
    for field, value in changes.items():
        setattr(customer, field, value)
    db.commit()
    db.refresh(customer)
    return customer


@router.delete("/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    customer = _get_or_404(db, customer_id)
    db.delete(customer)
    db.commit()


@router.get("/{customer_id}/invoices", response_model=list[InvoiceRead])
def list_customer_invoices(customer_id: int, db: Session = Depends(get_db)):
    _get_or_404(db, customer_id)
    return db.query(Invoice).filter(Invoice.customer_id == customer_id).order_by(Invoice.id).all()
