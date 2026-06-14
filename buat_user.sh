#!/bin/bash

# Pastikan script dijalankan sebagai root/sudo
if [ "$EUID" -ne 0 ]; then
  echo "Harap jalankan script ini menggunakan sudo!"
  exit 1
fi

FILE_USER="daftar_user.txt"

# Cek apakah file daftar user ada
if [ ! -f "$FILE_USER" ]; then
  echo "File $FILE_USER tidak ditemukan!"
  exit 1
fi

# Membaca file baris demi baris
while IFS= read -r username || [ -n "$username" ]; do
  # Mengabaikan baris kosong
  [ -z "$username" ] && continue

  # Cek apakah user sudah ada di sistem
  if id "$username" &>/dev/null; then
    echo "User '$username' sudah ada, dilewati."
  else
    # Format password: namauser@123
    PASSWORD="${username}@123"

    # Membuat user baru dengan direktori home dan shell bash
    useradd -m -s /bin/bash "$username"

    # Mengatur password secara otomatis
    echo "${username}:${PASSWORD}" | chpasswd

    echo "User '$username' berhasil dibuat dengan password: $PASSWORD"
  fi
done < "$FILE_USER"
