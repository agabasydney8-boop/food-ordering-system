from flask import Flask, request, render_template, redirect
from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        customer = request.form['customer']

        rice_qty = int(request.form.get('rice', 0))
        chicken_qty = int(request.form.get('chicken', 0))
        soda_qty = int(request.form.get('soda', 0))

        rice_total = rice_qty * 8000
        chicken_total = chicken_qty * 15000
        soda_total = soda_qty * 2000

        grand_total = rice_total + chicken_total + soda_total

        connection = sqlite3.connect('orders.db')
        cursor = connection.cursor()

        cursor.execute('''
        INSERT INTO orders (customer, rice, chicken, soda, total)
        VALUES (?, ?, ?, ?, ?)
        ''', (customer, rice_qty, chicken_qty, soda_qty, grand_total))

        connection.commit()
        connection.close()

        return render_template(
            'summary.html',
            customer=customer,
            rice_qty=rice_qty,
            chicken_qty=chicken_qty,
            soda_qty=soda_qty,
            rice_total=rice_total,
            chicken_total=chicken_total,
            soda_total=soda_total,
            grand_total=grand_total
        )

    return render_template('index.html')

@app.route('/orders')
def orders():
    connection = sqlite3.connect('orders.db')
    cursor = connection.cursor()

    cursor.execute('SELECT id, customer, rice, chicken, soda, total, status FROM orders')
    all_orders = cursor.fetchall()

    connection.close()

    return render_template('orders.html', orders=all_orders)

@app.route('/done/<int:order_id>')
def mark_done(order_id):
    connection = sqlite3.connect('orders.db')
    cursor = connection.cursor()

    cursor.execute("UPDATE orders SET status='Done' WHERE id=?", (order_id,))

    connection.commit()
    connection.close()

    return redirect('/orders')
if __name__ == '__main__':
    import os

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)