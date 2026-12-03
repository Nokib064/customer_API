from sqlalchemy import create_engine
from sqlalchemy.orm import  Session, sessionmaker
from fastapi import FastAPI, Depends, HTTPException
from typing import List
from models import Customer
from schemas import CustomerOut
import os
from dotenv import load_dotenv

load_dotenv()

URL = os.getenv("DATABASE_URL")

engine = create_engine(URL)


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/customers', response_model=List[CustomerOut])
def get_all_customers(db: Session = Depends(get_db)):
    return db.query(Customer).all()


@app.get('/customers/{customer_id}', response_model=CustomerOut)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.id == customer_id).first()
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

