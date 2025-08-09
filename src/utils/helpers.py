def save_to_pdf(content, filepath):
    from reportlab.pdfgen import canvas
    c = canvas.Canvas(filepath)
    c.drawString(100, 750, content)
    c.save()
