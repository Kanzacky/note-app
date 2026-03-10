from flask import Flask, render_template, request, redirect, url_for
import json
import os
import time
from datetime import datetime

app = Flask(__name__)

DATA_FILE = 'data_catatan.json'

def ambil_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r') as f:
        try:
            return json.load(f)
        except:
            return []

def simpan_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

@app.route('/')
def index():
    notes = ambil_data()
    return render_template('index.html', data=notes)

@app.route('/tambah', methods=['POST'])
def tambah():
    isi = request.form.get('isi_catatan')
    if isi:
        semua_catatan = ambil_data()
        # Generate unique ID based on timestamp
        new_id = int(time.time() * 1000)
        
        # Current formatted time
        now = datetime.now().strftime("%d %b %Y, %H:%M")
        
        itembaru = {
            'id': new_id,
            'isi': isi,
            'dibuat_pada': now
        }
        semua_catatan.insert(0, itembaru)  # Insert at the beginning so newest is on top
        simpan_data(semua_catatan)
    return redirect('/')

@app.route('/hapus/<int:id_catatan>', methods=['POST'])
def hapus(id_catatan):
    data = ambil_data()
    data_baru = [n for n in data if n['id'] != id_catatan]
    simpan_data(data_baru)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
