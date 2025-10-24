from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
import crud, models, schemas
from utils import generate_invoice_pdf

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Billing Software API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/clients/", response_model=schemas.ClientOut)
def create_client(client: schemas.ClientCreate, db: Session = Depends(get_db)):
    return crud.create_client(db, client)


@app.post("/invoices/", response_model=schemas.InvoiceOut)
def create_invoice(invoice: schemas.InvoiceCreate, db: Session = Depends(get_db)):
    inv = crud.create_invoice(db, invoice)
    client = db.query(models.Client).get(inv.client_id)
    lines = db.query(models.InvoiceLine).filter_by(invoice_id=inv.id).all()
    generate_invoice_pdf(inv, client, lines, filename=f"invoice_{inv.invoice_number}.pdf")
    return inv


@app.get("/")
def root():
    return {"message": "Billing software API is running"}