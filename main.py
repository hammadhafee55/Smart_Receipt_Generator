from flask import Flask, render_template, request, jsonify, send_from_directory
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os
import datetime

app = Flask(__name__)

# Folder to save receipts
SAVE_FOLDER = 'static/receipts'
os.makedirs(SAVE_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')  # Your existing HTML file

@app.route('/save_receipt', methods=['POST'])
def save_receipt():
    data = request.json
    name = data.get('customer_name', 'Unknown')
    items = data.get('items', [])
    total = data.get('total', '0.00')

    # Create PDF filename
    timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"receipt_{timestamp}.pdf"
    filepath = os.path.join(SAVE_FOLDER, filename)

    # Create PDF
    c = canvas.Canvas(filepath, pagesize=letter)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(200, 750, "Smart Receipt Generator")
    c.setFont("Helvetica", 12)
    c.drawString(50, 720, f"Customer Name: {name}")
    c.drawString(50, 700, f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Table Header
    c.drawString(50, 670, "Item")
    c.drawString(250, 670, "Quantity")
    c.drawString(350, 670, "Price")

    y = 650
    for item in items:
        c.drawString(50, y, item['name'])
        c.drawString(250, y, str(item['quantity']))
        c.drawString(350, y, f"{item['price']}")
        y -= 20

    c.drawString(50, y - 20, f"Total: {total}")
    c.showPage()
    c.save()

    return jsonify({"status": "success", "file": filename})

@app.route('/download/<filename>')
def download_file(filename):
    return send_from_directory(SAVE_FOLDER, filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
