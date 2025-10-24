from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_invoice_pdf(invoice, client, lines, filename="invoice.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, height - 50, "INVOICE")

    c.setFont("Helvetica", 12)
    c.drawString(50, height - 100, f"Invoice No: {invoice.invoice_number}")
    c.drawString(50, height - 120, f"Client: {client.name}")
    c.drawString(50, height - 140, f"Email: {client.email or '-'}")

    y = height - 200
    c.drawString(50, y, "Description")
    c.drawString(300, y, "Qty")
    c.drawString(350, y, "Unit Price")
    c.drawString(450, y, "Total")

    y -= 20
    for line in lines:
        c.drawString(50, y, line.description)
        c.drawString(300, y, str(line.quantity))
        c.drawString(350, y, f"{line.unit_price:.2f}")
        c.drawString(450, y, f"{line.line_total:.2f}")
        y -= 20

    y -= 20
    c.drawString(350, y, "Subtotal:")
    c.drawString(450, y, f"{invoice.subtotal:.2f}")
    y -= 15
    c.drawString(350, y, "Tax (10%):")
    c.drawString(450, y, f"{invoice.tax:.2f}")
    y -= 15
    c.drawString(350, y, "Total:")
    c.drawString(450, y, f"{invoice.total:.2f}")

    c.save()
    return filename