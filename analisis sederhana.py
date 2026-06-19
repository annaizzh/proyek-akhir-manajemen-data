from flask import Flask
import psycopg2
import pandas as pd

app = Flask(__name__)

connection_config = {
    "host": "localhost",
    "port": "5433",          
    "database": "postgres",
    "user": "postgres",
    "password": "rahasia"    
}

@app.route('/')
def home():
    try:
        # 1. Hubungkan ke Database Docker
        conn = psycopg2.connect(**connection_config)
        cursor = conn.cursor()
        
        # 2. Buat Tabel jika belum ada
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS penjualan (
                id SERIAL PRIMARY KEY,
                produk VARCHAR(50),
                jumlah INT,
                harga_satuan INT
            );
        """)
        
        # 3. Masukkan data sampel jika kosong
        cursor.execute("SELECT COUNT(*) FROM penjualan;")
        if cursor.fetchone()[0] == 0:
            cursor.execute("""
                INSERT INTO penjualan (produk, jumlah, harga_satuan) VALUES
                ('Laptop', 5, 7000000),
                ('Mouse', 15, 150000),
                ('Keyboard', 10, 400000),
                ('Monitor', 4, 2500000);
            """)
            conn.commit()

        # 4. Ambil dan Analisis Data dengan Pandas
        query = "SELECT produk, jumlah, harga_satuan, (jumlah * harga_satuan) AS total_pendapatan FROM penjualan;"
        df = pd.read_sql_query(query, conn)
        total_semua = df['total_pendapatan'].sum()

        cursor.close()
        conn.close()

        # 5. Ubah tabel Pandas menjadi tabel HTML agar bisa tampil cantik di Browser
        tabel_html = df.to_html(classes='table table-striped', index=False)
        
        # Tampilan HTML yang akan muncul di browser via HTTP
        html_output = f"""
        <html>
            <head>
                <title>Analisis Data Penjualan Docker</title>
                <style>
                    body {{ font-family: Arial, sans-serif; margin: 40px; background-color: #f4f6f9; }}
                    h1 {{ color: #333; }}
                    table {{ border-collapse: collapse; width: 100%; background: white; margin-top: 20px; }}
                    th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }}
                    th {{ background-color: #007bff; color: white; }}
                    .total {{ font-size: 18px; font-weight: bold; color: #28a745; margin-top: 20px; }}
                </style>
            </head>
            <body>
                <h1>--- HASIL ANALISIS DATA DARI DOCKER ---</h1>
                {tabel_html}
                <div class="total">Total Pendapatan Seluruh Produk: Rp {total_semua:,}</div>
                <p style="color: gray; font-size: 12px; margin-top: 30px;">Koneksi database PostgreSQL di Docker ditutup dengan aman.</p>
            </body>
        </html>
        """
        return html_output

    except Exception as error:
        return f"<h3>Gagal melakukan analisis data: {error}</h3>"

if __name__ == '__main__':
    # Menjalankan server HTTP di port 5000
    app.run(host='0.0.0.0', port=5000)