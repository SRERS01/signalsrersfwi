
import re
import json
import os
import hashlib
import getpass
import webbrowser

from pathlib import Path
from datetime import datetime, timezone


# Project directories
BASE = Path.home() / "phone_recovery"
EVIDENCE = BASE / "evidence"

BASE.mkdir(exist_ok=True)
EVIDENCE.mkdir(exist_ok=True)


def validate_imei(imei):
    if not re.fullmatch(r"\d{15}", imei):
        return False

    digits = [int(x) for x in imei]

    total = 0

    for i, digit in enumerate(digits):
        if i % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit

    return total % 10 == 0


def sha256_file(path):
    digest = hashlib.sha256()

    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            digest.update(chunk)

    return digest.hexdigest()


def collect_device():
    print("\n=== DEVICE IDENTIFICATION ===")

    imei = getpass.getpass("Enter IMEI from original box: ").strip()

    if not validate_imei(imei):
        print("[-] Invalid IMEI checksum or format")
        return

    model = input("Phone model: ").strip()
    serial = input("Serial number (optional): ").strip()

    record = {
        "device": model,
        "imei": imei,
        "serial_number": serial,
        "incident_type": "Stolen phone",
        "recorded_at": datetime.now(timezone.utc).isoformat(),
        "imei_checksum_valid": True
    }

    filename = EVIDENCE / "device_record.json"

    filename.write_text(
        json.dumps(record, indent=4),
        encoding="utf-8"
    )

    os.chmod(filename, 0o600)

    print("\n[+] IMEI validated")
    print("[+] Device record saved")
    print("[+] SHA256:", sha256_file(filename))


def recovery_portal():
    print("\nOpening Google's device recovery service...")
    webbrowser.open("https://android.com/find")


def main():
    while True:
        print("""
=================================
       PHONE RECOVERY TOOL
=================================

1. Validate and record device
2. Open Google recovery
3. Exit
""")

        choice = input("Select: ").strip()

        if choice == "1":
            collect_device()

        elif choice == "2":
            recovery_portal()

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid selection")


if __name__ == "__main__":
    main()
