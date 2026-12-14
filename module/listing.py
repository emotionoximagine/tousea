import os
import re
import shutil
import tempfile
import zipfile
import pandas as pd
import openpyxl
import PIL

# ==============================================================================
# KONFIGURASI FILE & MAPPING
# ==============================================================================
DATA_FILE = "data/DATA.xlsx"            # File sumber data
DATA_SHEET = "INCLUDE TAX"         # Nama sheet sumber data
TEMPLATE_FILE = "template/TEMPLATE.xlsx"    # File template
TEMPLATE_SHEET = "DATA"            # Nama sheet pada template yang akan diisi
OUTPUT_DIR = r"C:\Users\Asus\Documents\SURAT LISTING 2026\SURAT LISTING + PAJAK\DESEMBER"  # Folder penyimpanan hasil generate

# Baris awal data pada file sumber (baris 3 di Excel = index 2 pada 0-based)
DATA_START_ROW = 3

# Nilai default BATAS BAYAR (B5) jika kolom I tidak ada / kosong di file data
DEFAULT_BATAS_BAYAR = "31 JANUARI 2027"

# Mapping kolom tunggal (dari baris pertama tiap grup) ke sel target di sheet DATA
# Indeks kolom Excel: A=0, B=1, C=2, D=3, E=4, F=5, G=6, H=7, I=8
# CATATAN: Di file "1 - 8 DESEMBER.xlsx", kolom hanya sampai H (tidak ada kolom I).
# Sel DATA!B5 dipakai oleh Sheet1 sebagai BATAS BAYAR. Jika belum ada di file data,
# nilai B5 diisi DEFAULT_BATAS_BAYAR.
HEADER_MAPPING = {
    2: "B4",  # Kolom C (NO)         -> B4 (INVOICE NO)
    8: "B5",  # Kolom I              -> B5 (BATAS BAYAR)
    4: "B6",  # Kolom E (NAMA)       -> B6 (NAMA)
    5: "B7",  # Kolom F (JABATAN)    -> B7 (JABATAN)
    6: "B8",  # Kolom G (PERUSAHAAN) -> B8 (PERUSAHAAN)
    7: "B9",  # Kolom H (TELP)       -> B9 (NO TELP)
}

# Default value per sel target (dipakai jika data sumber tidak ada / kosong)
HEADER_DEFAULTS = {
    "B5": DEFAULT_BATAS_BAYAR,
}

# Di sheet DATA, baris 11 adalah header ("ID"), data item dimulai dari baris 12
# karena Sheet1 membaca =INDEX(DATA!$B$12:$B$104, ...) dan =COUNT(DATA!$A$12:$A$29)
TABLE_START_ROW = 12
TABLE_MAPPING = {
    0: "C",  # Kolom A (BARCODE) -> C12, C13, ...
    1: "B",  # Kolom B (NAMA)    -> B12, B13, ...
}

GROUP_COL_INDEX = 2  # Kolom C (NO) sebagai unique column untuk grouping
BRAND_COL_INDEX = 3  # Kolom D (BRAND) -> dipakai untuk nama file


def sanitize_filename(name: str) -> str:
    """Membersihkan karakter ilegal pada nama file."""
    return re.sub(r'[\\/:*?"<>|]', "_", str(name)).strip()


def build_brand_label(group_df) -> str:
    """Gabungkan brand unik dalam 1 nomor dengan separator '_' (urutan sesuai kemunculan)."""
    brands = []
    seen = set()
    for val in group_df[BRAND_COL_INDEX]:
        brand = str(val).strip()
        key = brand.upper()
        if brand and key not in seen:
            seen.add(key)
            brands.append(brand)
    return sanitize_filename("_".join(brands))


def preserve_template_drawings(template_path: str, output_path: str) -> None:
    """Memastikan file gambar & XML drawing asli dari template tetap utuh di output."""
    with zipfile.ZipFile(template_path, "r") as tpl_zip:
        tpl_assets = {
            name: tpl_zip.read(name)
            for name in tpl_zip.namelist()
            if name.startswith("xl/media/") or name.startswith("xl/drawings/")
        }

    if not tpl_assets:
        return

    fd, tmp_path = tempfile.mkstemp(suffix=".xlsx")
    os.close(fd)
    try:
        with zipfile.ZipFile(output_path, "r") as out_zip, zipfile.ZipFile(
            tmp_path, "w", zipfile.ZIP_DEFLATED
        ) as new_zip:
            written = set()
            for item in out_zip.infolist():
                if item.filename in tpl_assets:
                    new_zip.writestr(item.filename, tpl_assets[item.filename])
                else:
                    new_zip.writestr(item, out_zip.read(item.filename))
                written.add(item.filename)

            for name, data in tpl_assets.items():
                if name not in written:
                    new_zip.writestr(name, data)

        shutil.move(tmp_path, output_path)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def generate_files(
    data_file=DATA_FILE,
    template_file=TEMPLATE_FILE,
    output_dir=OUTPUT_DIR,
):
    if not os.path.exists(data_file):
        raise FileNotFoundError(f"File data tidak ditemukan: {data_file}")
    if not os.path.exists(template_file):
        raise FileNotFoundError(f"File template tidak ditemukan: {template_file}")

    os.makedirs(output_dir, exist_ok=True)

    # Baca data menggunakan pandas dengan dtype=str agar angka '0' di depan tidak hilang
    df = pd.read_excel(
        data_file,
        sheet_name=DATA_SHEET,
        header=None,
        skiprows=DATA_START_ROW - 1,
        dtype=str,
        keep_default_na=False,
    )

    df = df[df[GROUP_COL_INDEX].str.strip() != ""].copy()
    if df.empty:
        print("Tidak ada data yang dapat diproses.")
        return

    grouped = df.groupby(GROUP_COL_INDEX, sort=False)
    generated_count = 0

    for group_val, group_df in grouped:
        wb = openpyxl.load_workbook(template_file)
        if TEMPLATE_SHEET not in wb.sheetnames:
            raise ValueError(f"Sheet '{TEMPLATE_SHEET}' tidak ditemukan di {template_file}")

        ws = wb[TEMPLATE_SHEET]
        first_row = group_df.iloc[0]

        # 1. Isi sel header tunggal (B4 - B9), pakai default jika data kosong/tidak ada
        for col_idx, target_cell in HEADER_MAPPING.items():
            value = ""
            if col_idx < len(first_row):
                value = str(first_row[col_idx]).strip()
            if not value:
                value = HEADER_DEFAULTS.get(target_cell, "")
            ws[target_cell] = value

        # 2. Bersihkan sisa ID/item bawaan template mulai dari baris 12 ke bawah
        clear_end = max(ws.max_row, TABLE_START_ROW + len(group_df) + 5)
        for r in range(TABLE_START_ROW, clear_end + 1):
            ws[f"A{r}"] = None
            ws[f"B{r}"] = None
            ws[f"C{r}"] = None

        # 3. Isi nomor urut ID (kolom A) dan daftar item mulai dari baris 12
        for offset, (_, row) in enumerate(group_df.iterrows()):
            current_row = TABLE_START_ROW + offset
            ws[f"A{current_row}"] = offset + 1  # ID 1, 2, 3, ... untuk rumus COUNT di Sheet1
            for col_idx, target_col_letter in TABLE_MAPPING.items():
                if col_idx < len(row):
                    ws[f"{target_col_letter}{current_row}"] = str(row[col_idx]).strip()

        # 4. Simpan file output & pertahankan gambar/drawing asli template
        safe_no = sanitize_filename(group_val)
        brand = build_brand_label(group_df)
        output_filename = f"SURAT LISTING + PPN NO {safe_no} BRAND {brand}.xlsx"
        output_path = os.path.join(output_dir, output_filename)
        wb.save(output_path)
        preserve_template_drawings(template_file, output_path)
        generated_count += 1
        print(f"[{generated_count}] Berhasil dibuat: {output_path} ({len(group_df)} item)")

    print(f"\nSelesai! Total {generated_count} file berhasil di-generate di folder '{output_dir}'.")