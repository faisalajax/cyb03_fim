import os
import hashlib
import json
import sys

MONITORED_DIR = os.getenv("FIM_MONITORED_DIR", "/srv/monitored")
BASELINE_FILE = os.getenv("FIM_BASELINE_FILE", "/app/data/baseline.json")

def calculate_sha256(filepath):
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except Exception:
        return None

def scan_monitored_directory():
    file_hashes = {}
    if not os.path.exists(MONITORED_DIR):
        return file_hashes

    for root, _, files in os.walk(MONITORED_DIR):
        for file in files:
            full_path = os.path.join(root, file)
            file_hashes[full_path] = calculate_sha256(full_path)
            
    return file_hashes

def create_baseline():
    hashes = scan_monitored_directory()
    os.makedirs(os.path.dirname(BASELINE_FILE), exist_ok=True)
    with open(BASELINE_FILE, "w") as f:
        json.dump(hashes, f, indent=4)
    print(f"[+] Baseline berhasil dibuat dan disimpan di: {BASELINE_FILE}")

def check_integrity():
    if not os.path.exists(BASELINE_FILE):
        print("[-] Baseline belum ada. Jalankan 'python3 fim_core.py --init' dulu!")
        return

    with open(BASELINE_FILE, "r") as f:
        baseline = json.load(f)

    current = scan_monitored_directory()
    print("\n--- HASIL PEMERIKSAAN INTEGRITAS ---")

    changes_detected = False

    # Deteksi perubahan dan penghapusan
    for path, old_hash in baseline.items():
        if path not in current:
            print(f"[TERHAPUS]     : {path}")
            changes_detected = True
        elif current[path] != old_hash:
            print(f"[DIMODIFIKASI] : {path}")
            changes_detected = True

    # Deteksi penambahan berkas baru
    for path in current:
        if path not in baseline:
            print(f"[BERKAS BARU]  : {path}")
            changes_detected = True

    if not changes_detected:
        print("[AMAN] Tidak ada perubahan pada direktori pemantauan.")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--init":
        create_baseline()
    elif len(sys.argv) > 1 and sys.argv[1] == "--check":
        check_integrity()
    else:
        print("Penggunaan:")
        print("  python3 fim_core.py --init   (Buat baseline awal)")
        print("  python3 fim_core.py --check  (Cek perubahan berkas)")
