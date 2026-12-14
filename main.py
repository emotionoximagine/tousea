# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import os
from pathlib import Path

from module.flush import bot_flush
from module.listing import generate_files
from module.pembelian import bot_beli
from module.po import bot_po

LEBAR = 58
GARIS = "=" * LEBAR
BATAS = "-" * LEBAR

BASE_DIR = Path(__file__).parent

unused = "data/unused.txt"
po = "data/data.txt"
tj = "data/tj.txt"
listing = "data/DATA.xlsx"


def validasi_file(nama_file):
    path_file = BASE_DIR / nama_file

    while True:
        jawab = input(f"Sudah edit file '{nama_file}'? [y/n]: ").strip().lower()

        if jawab in ("y", "ya", "sudah", "1"):
            return path_file

        if jawab in ("n", "no", "belum", "tidak", "0"):
            if not path_file.exists():
                path_file.touch()
                print(f"[INFO] File '{nama_file}' belum ada, dibuat file baru.")

            print(f"[INFO] Membuka '{path_file}'...")
            os.startfile(path_file)
            input("Edit file terlebih dahulu, lalu tekan Enter jika sudah selesai...")
            return path_file

        print("[WARN] Masukkan 'y' (sudah) atau 'n' (belum).")


def tampilkan_selamat_datang():
    menu = [
        ("[1]", "bot_po", "Bot purchase order"),
        ("[2]", "bot_pembelian_langsung", "Bot pembelian langsung"),
        ("[3]", "bot_flushout", "Bot centang flushout"),
        ("[4]", "bot_listing", "Bot generate file listing"),
        ("[0]", "exit", "Keluar dari CLI"),
    ]

    print()
    print(GARIS)
    print("NEWCENTRALBOT - NCB".center(LEBAR))
    print("CLI Assistant & Automation System".center(LEBAR))
    print(GARIS)
    print("Selamat datang! Sistem siap digunakan.")
    print(BATAS)
    print("Daftar menu:")
    for nomor, kode, deskripsi in menu:
        print(f"  {nomor:<4} {kode:<24} - {deskripsi}")
    print(GARIS)
    print()


def tampilkan_penutup():
    print()
    print(GARIS)
    print("NEWCENTRALBOT - NCB".center(LEBAR))
    print("Sesi CLI Berakhir".center(LEBAR))
    print(BATAS)
    print("Terima kasih telah menggunakan NEWCENTRALBOT.".center(LEBAR))
    print("Semua proses telah dihentikan dengan aman.".center(LEBAR))
    print(GARIS)
    print()


def start():
    tampilkan_selamat_datang()

    while True:
        pilihan = input("Pilih menu [0-4]: ").strip()

        if pilihan == "1":
            validasi_file(po)
            bot_po()
            tampilkan_penutup()
            break
        elif pilihan == "2":
            validasi_file(tj)
            bot_beli()
            tampilkan_penutup()
            break
        elif pilihan == "3":
            validasi_file(unused)
            bot_flush()
            tampilkan_penutup()
            break
        elif pilihan == "4":
            validasi_file(listing)
            generate_files()
            tampilkan_penutup()
            break
        elif pilihan == "0":
            tampilkan_penutup()
            break
        else:
            print("[WARN] Pilihan tidak sesuai. Masukkan angka 0 sampai 4.")


if __name__ == "__main__":
    start()