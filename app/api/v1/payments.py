from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.payment import Payment
from app.schema.payment_schema import (
    PaymentCreate,
    PaymentResponse,
    PaymentListResponse,
)
from app.core.security import require_scope

router = APIRouter(
    prefix="/v1/payments",
    tags=["payments"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("", response_model=PaymentResponse)
def create_payment(
    data: PaymentCreate,
    db: Session = Depends(get_db),
    api_key=Depends(require_scope("payments:write")),
):
    payment = Payment(
        amount=data.amount,
        currency=data.currency,
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment


@router.get("/{payment_id}", response_model=PaymentResponse)
def get_payment(
    payment_id: int,
    db: Session = Depends(get_db),
    api_key=Depends(require_scope("payments:read")),
):
    return db.query(Payment).filter(Payment.id == payment_id).first()


@router.get("", response_model=PaymentListResponse)
def list_payments(
    limit: int = Query(10, le=50),
    offset: int = 0,
    db: Session = Depends(get_db),
    api_key=Depends(require_scope("payments:read")),
):
    items = db.query(Payment).offset(offset).limit(limit).all()
    return {
        "items": items,
        "limit": limit,
        "offset": offset,
    }
