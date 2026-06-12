import hashlib
from pathlib import Path

SAMPLE_FILE = Path(__file__).resolve().parents[1] / "data" / "sample_evidence.txt"


def generate_sha256(file_path):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as file:
        for block in iter(lambda: file.read(4096), b""):
            sha256.update(block)
    return sha256.hexdigest()


if __name__ == "__main__":
    print("Digital Evidence Hash Report")
    print("-" * 35)
    print(f"File: {SAMPLE_FILE.name}")
    print(f"SHA-256: {generate_sha256(SAMPLE_FILE)}")
