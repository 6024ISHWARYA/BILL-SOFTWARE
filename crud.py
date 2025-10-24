from sqlalchemy.orm import Session
from models import Client, Invoice, InvoiceLine
from schemas import ClientCreate, InvoiceCreate
from datetime import datetime

def create_client(db: Session, client: ClientCreate):
    db_client = Client(**client.dict())
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client


def create_invoice(db: Session, invoice_data: InvoiceCreate):
    subtotal = sum(line.quantity * line.unit_price for line in invoice_data.lines)
    tax = subtotal * 0.10  # example 10% tax
    total = subtotal + tax

    invoice_number = f"INV-{int(datetime.now().timestamp())}"

    invoice = Invoice(
        client_id=invoice_data.client_id,
        invoice_number=invoice_number,
        issue_date=invoice_data.issue_date,
        due_date=invoice_data.due_date,
        subtotal=subtotal,
        tax=tax,
        total=total
    )
    db.add(invoice)
    db.commit()
    db.refresh(invoice)

    for line in invoice_data.lines:
        db_line = InvoiceLine(
            invoice_id=invoice.id,
            description=line.description,
            quantity=line.quantity,
            unit_price=line.unit_price,
            line_total=line.quantity * line.unit_price
        )
        db.add(db_line)
    db.commit()

    return invoice