#!/bin/bash

# Mengambil persentase kapasitas harddisk yang digunakan pada direktori utama (/)
KAPASITAS_TERPAKAI=$(df / | awk 'NR==2 {print $5}' | sed 's/%//')

# Menghitung sisa space hdd
SISA_SPACE=$((100 - KAPASITAS_TERPAKAI))

# Menampilkan report sesuai format soal
echo "====================================="
echo "Report: Notifikasi space hdd anda tinggal $SISA_SPACE%"
echo "====================================="

# Opsional: Memberikan peringatan khusus jika space kritis di bawah 20%
if [ $SISA_SPACE -le 20 ]; then
  echo "PERINGATAN: Kapasitas penyimpanan Anda sudah hampir penuh!"
fi
