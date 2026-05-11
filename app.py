from flask import Flask, jsonify
import os

app = Flask(__name__)


@app.route('/')
def beranda():
    return jsonify({
        'pesan': 'Aplikasi Kehadiran Mahasiswa',
        'status': 'aktif',
        'versi': '1.0.0',
        'platform': 'Railway PaaS'
    })


@app.route('/kesehatan')
def cek_kesehatan():
    return jsonify({
        'status': 'sehat',
        'pesan': 'Aplikasi berjalan dengan baik'
    })


@app.route('/mahasiswa')
def daftar_mahasiswa():
    return jsonify({
        'data': [
            {
                'nim': '123456789',
                'nama': 'Aldo Wardana',
                'kelas': 'BBK3CAB3',
                'status_kehadiran': 'Hadir'
            },
            {
                'nim': '987654321',
                'nama': 'Budi Santoso',
                'kelas': 'BBK3CAB3',
                'status_kehadiran': 'Izin'
            },
            {
                'nim': '112233445',
                'nama': 'Siti Aminah',
                'kelas': 'BBK3CAB3',
                'status_kehadiran': 'Hadir'
            }
        ]
    })


@app.route('/tentang')
def tentang():
    return jsonify({
        'nama_aplikasi': 'Aplikasi Kehadiran Mahasiswa',
        'deskripsi': 'Aplikasi web sederhana untuk tugas Platform as a Service',
        'framework': 'Flask',
        'bahasa_pemrograman': 'Python',
        'deployment': 'Railway'
    })


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)