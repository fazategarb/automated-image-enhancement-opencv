import cv2
import os
import glob
import matplotlib.pyplot as plt

# --- KONFIGURASI FILES ---
INPUT_FOLDER = "dataset/tshirt/*.jpg"   # Folder asal gambar
OUTPUT_FOLDER = "output_processed/"     # Folder hasil
RESIZE_DIM = (224, 224)                 # Ukuran standar

def process_tshirt_pipeline(image_path):
    # ----------------------------------------------------------------------------------------------------
    #  Fungsi utama untuk memproses gambar kaos. Melakukan resizing, konversi ke grayscale, dan filtering.
    # ----------------------------------------------------------------------------------------------------
    img = cv2.imread(image_path)
    if img is None:
        print(f"Gagal memuat: {image_path}")
        return None, None

    # Resizing
    resized_img = cv2.resize(img, RESIZE_DIM)
    
    # Konversi ke Grayscale
    gray_img = cv2.cvtColor(resized_img, cv2.COLOR_BGR2GRAY)

    # Filtering (CLAHE untuk menonjolkan tekstur/cacat)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    final_img = clahe.apply(gray_img)
    
    # Kembalikan gambar asli (dalam RGB untuk plotting) dan hasil proses
    return cv2.cvtColor(resized_img, cv2.COLOR_BGR2RGB), final_img

# --- EKSEKUSI UTAMA ---
if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

image_list = glob.glob(INPUT_FOLDER)
print(f"Total gambar ditemukan: {len(image_list)}")

samples = [] # Untuk menyimpan data visualisasi laporan
processed_count = 0
skipped_count = 0

for path in image_list:
    filename = os.path.basename(path)
    output_path = os.path.join(OUTPUT_FOLDER, f"proc_{filename}")

    # CEK APAKAH FILE SUDAH ADA (Logika Efisiensi)
    if os.path.exists(output_path):
        skipped_count += 1
        # Tetap ambil gambar untuk sampel laporan jika diperlukan
        if len(samples) < 5:
             orig, proc = process_tshirt_pipeline(path)
             samples.append((orig, proc))
        continue

    # JALANKAN PIPELINE JIKA BELUM ADA
    orig, proc = process_tshirt_pipeline(path)
    # Jika proses gagal (misal file rusak), lewati dan catat
    if orig is None or proc is None:
        print(f"Proses gagal untuk: {path}")
        continue
    # Simpan hasil proses dan update hitungan
    if proc is not None:
        cv2.imwrite(output_path, proc)
        processed_count += 1
        
        # Simpan sampel untuk visualisasi (maksimal 5)
        if len(samples) < 5:
            samples.append((orig, proc))

print(f"Ringkasan: {processed_count} diproses, {skipped_count} dilewati (sudah ada).")

# --- VISUALISASI UNTUK LAPORAN ---
if samples:
    plt.figure(figsize=(15, 6))
    for i, (orig, proc) in enumerate(samples):
        # Baris 1: Gambar Asli
        plt.subplot(2, 5, i + 1)
        plt.imshow(orig)
        plt.title(f"Original {i+1}")
        plt.axis('off')
        
        # Baris 2: Gambar Sesudah Filter
        plt.subplot(2, 5, i + 6)
        plt.imshow(proc, cmap='gray')
        plt.title(f"Processed {i+1}")
        plt.axis('off')

    plt.tight_layout()
    plt.show()
else:
    print("Tidak ada gambar untuk ditampilkan.")