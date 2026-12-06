import os
from flask import Flask, render_template, request, redirect, url_for
import database_connector as db

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, template_folder=os.path.join(BASE_DIR, 'templates'))
db.create_db_table()


@app.route('/')
def index():
    books = db.get_all_items()
    return render_template('index.html', books=books)


@app.route('/add', methods=['POST'])
def add():
    data = {
        'title': request.form['title'].strip(),
        'author': request.form['author'].strip(),
        'year': int(request.form['year']),
        'status': request.form.get('status', 'available')
    }
    if data['title'] and data['author']:
        db.insert_item(data)
    return redirect(url_for('index'))


@app.route('/edit/<int:item_id>', methods=['GET', 'POST'])
def edit(item_id):
    book = db.get_item_by_id(item_id)
    if not book:
        return redirect(url_for('index'))

    if request.method == 'POST':
        new_data = {
            'title': request.form['title'].strip(),
            'author': request.form['author'].strip(),
            'year': int(request.form['year']),
            'status': request.form['status']
        }
        db.update_item(item_id, new_data)
        return redirect(url_for('index'))

    return render_template('edit.html', book=book)


@app.route('/delete/<int:item_id>', methods=['POST'])
def delete(item_id):
    db.delete_item(item_id)
    return redirect(url_for('index'))