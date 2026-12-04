import os
import json
import hashlib
import hmac
import math
import yaml
from datetime import datetime

def load_config(config_path="config/config.yaml"):
    with open(config_path, "r") as f:
        return yaml.safe_load(f)

def get_or_create_hmac_key(key_path):
    if os.path.exists(key_path):
        with open(key_path, "rb") as f:
            return f.read()
    else:
        key = os.urandom(32)
        os.makedirs(os.path.dirname(key_path), exist_ok=True)
        with open(key_path, "wb") as f:
            f.write(key)
        os.chmod(key_path, 0o400)
        return key

def calculate_sha256(filepath):
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            sha256.update(block)
    return sha256.hexdigest()

def calculate_entropy(filepath):
    with open(filepath, "rb") as f:
        data = f.read()
    if not data:
        return 0.0
    entropy = 0
    for x in range(256):
        p_x = float(data.count(bytes([x]))) / len(data)
        if p_x > 0:
            entropy += - p_x * math.log2(p_x)
    return round(entropy, 4)

def generate_hmac_signature(key, files_dict):
    canonical_json = json.dumps(files_dict, sort_keys=True, separators=(',', ':'))
    return hmac.new(key, canonical_json.encode('utf-8'), hashlib.sha256).hexdigest()

def build_baseline(config_path="config/config.yaml"):
    cfg = load_config(config_path)
    monitored_dir = cfg["system"]["monitored_dir"]
    baseline_path = cfg["system"]["baseline_file"]
    key_path = cfg["system"]["hmac_key_file"]

    key = get_or_create_hmac_key(key_path)
    files_data = {}

    for root, _, files in os.walk(monitored_dir):
        for file in files:
            full_path = os.path.join(root, file)
            if os.path.islink(full_path):
                continue
            try:
                stat = os.stat(full_path)
                files_data[full_path] = {
                    "sha256": calculate_sha256(full_path),
                    "size": stat.st_size,
                    "mode": oct(stat.st_mode)[-4:],
                    "mtime": int(stat.st_mtime),
                    "entropy": calculate_entropy(full_path)
                }
            except Exception as e:
                print(f"[!] Gagal memproses {full_path}: {e}")

    signature = generate_hmac_signature(key, files_data)
    
    baseline_payload = {
        "version": 1,
        "created_at": datetime.now().astimezone().isoformat(),
        "roots": [monitored_dir],
        "files": files_data,
        "signature": signature
    }

    os.makedirs(os.path.dirname(baseline_path), exist_ok=True)
    with open(baseline_path, "w") as f:
        json.dump(baseline_payload, f, indent=4)

    print(f"[+] Baseline berhasil dibuat & dilindungi HMAC!")
    print(f"[+] Lokasi baseline: {baseline_path}")
    print(f"[+] Total berkas tercatat: {len(files_data)}")

if __name__ == "__main__":
    build_baseline()
