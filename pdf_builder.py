from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def render_pdf(report: dict, path: str):
    c = canvas.Canvas(path, pagesize=A4)
    width, height = A4

    x = 50
    y = height - 60

    c.setFont("Helvetica-Bold", 16)
    c.drawString(x, y, report["title"])
    y -= 25

    c.setFont("Helvetica", 11)
    c.drawString(x, y, f"Selskap: {report['company_name']}")
    y -= 15
    c.drawString(x, y, f"Generert: {report['generated_at']}")
    y -= 25

    for section in report["sections"]:
        c.setFont("Helvetica-Bold", 13)
        c.drawString(x, y, section["title"])
        y -= 18

        c.setFont("Helvetica", 11)
        for p in section["paragraphs"]:
            y = _draw_wrapped(c, p, x, y, width - 2*x)
            y -= 8

        if section["bullets"]:
            for b in section["bullets"]:
                y = _draw_wrapped(c, f"• {b}", x+10, y, width - 2*x - 10)
                y -= 3

        y -= 12
        if y < 100:
            c.showPage()
            y = height - 60

    # Disclaimer
    c.setFont("Helvetica-Oblique", 9)
    y -= 5
    _draw_wrapped(c, report["disclaimer"], x, y, width - 2*x)

    c.save()

def _draw_wrapped(c, text: str, x: int, y: int, max_width: int):
    # super-enkel wrapping
    words = text.split()
    line = ""
    for w in words:
        test = (line + " " + w).strip()
        if c.stringWidth(test, "Helvetica", 11) <= max_width:
            line = test
        else:
            c.drawString(x, y, line)
            y -= 14
            line = w
    if line:
        c.drawString(x, y, line)
        y -= 14
    return y
