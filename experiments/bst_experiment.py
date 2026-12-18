import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from structures.bst import BST

DATA_SIZE = 1000
SEED = 42
MISSING_QUERY_COUNT = 100

OUTPUT_DIR = ROOT / "experiments" / "output"
OUTPUT_FILE = OUTPUT_DIR / "bst_results.txt"


def build_bst(names):
    """Membuat BST dari daftar nama."""
    bst = BST()

    for name in names:
        inserted = bst.insert(name, name)

        if not inserted:
            raise ValueError(f"Key duplikat: {name}")

    return bst


def measure_search(bst, keys):
    """Mengukur jumlah node yang dikunjungi setiap pencarian."""
    visits = []

    for key in keys:
        bst.search(key)
        visits.append(bst.visited)

    average = sum(visits) / len(visits)

    return {
        "total": len(visits),
        "average": average,
        "minimum": min(visits),
        "maximum": max(visits),
    }


def run_experiment():
    sorted_names = [
        f"item_{i:04d}"
        for i in range(DATA_SIZE)
    ]

    random_names = sorted_names.copy()
    random.Random(SEED).shuffle(random_names)

    existing_queries = sorted_names.copy()

    missing_queries = [
        f"item_{i:04d}a"
        for i in range(0, DATA_SIZE, 10)
    ]

    sorted_bst = build_bst(sorted_names)
    random_bst = build_bst(random_names)

    sorted_height = sorted_bst.height()
    random_height = random_bst.height()

    sorted_existing = measure_search(
        sorted_bst, existing_queries
    )
    random_existing = measure_search(
        random_bst, existing_queries
    )

    sorted_missing = measure_search(
        sorted_bst, missing_queries
    )
    random_missing = measure_search(
        random_bst, missing_queries
    )

    lines = [
        "EKSPERIMEN KINERJA BINARY SEARCH TREE",
        "=" * 55,
        f"Jumlah data       : {DATA_SIZE}",
        f"Random seed       : {SEED}",
        f"Jumlah query ada  : {len(existing_queries)}",
        f"Jumlah query tidak ada: {len(missing_queries)}",
        "Definisi height   : jumlah edge dari root ke daun terdalam",
        "",
        "1. DATA TERURUT (ASCENDING)",
        "-" * 55,
        f"Jumlah node       : {DATA_SIZE}",
        f"Height            : {sorted_height}",
        f"Search berhasil   : {sorted_existing['total']} kali",
        f"Rata-rata visited : {sorted_existing['average']:.2f}",
        f"Visited minimum   : {sorted_existing['minimum']}",
        f"Visited maksimum  : {sorted_existing['maximum']}",
        f"Search gagal      : {sorted_missing['total']} kali",
        f"Rata-rata visited : {sorted_missing['average']:.2f}",
        "",
        "2. DATA ACAK",
        "-" * 55,
        f"Jumlah node       : {DATA_SIZE}",
        f"Height            : {random_height}",
        f"Search berhasil   : {random_existing['total']} kali",
        f"Rata-rata visited : {random_existing['average']:.2f}",
        f"Visited minimum   : {random_existing['minimum']}",
        f"Visited maksimum  : {random_existing['maximum']}",
        f"Search gagal      : {random_missing['total']} kali",
        f"Rata-rata visited : {random_missing['average']:.2f}",
        "",
        "3. PERBANDINGAN KOMPLEKSITAS TEORITIS",
        "-" * 55,
        "Data terurut:",
        "- Bentuk pohon cenderung miring.",
        "- Height dapat mencapai O(n).",
        "- Search dapat mencapai O(n).",
        "",
        "Data acak:",
        "- Bentuk pohon cenderung lebih seimbang.",
        "- Expected height dan search mendekati O(log n).",
        "- Hasil aktual bergantung pada urutan pengacakan.",
        "",
        "Catatan: visited menghitung jumlah node yang diperiksa",
        "selama satu operasi search, bukan waktu eksekusi.",
    ]

    report = "\n".join(lines)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(report, encoding="utf-8")

    print(report)
    print()
    print(f"Hasil disimpan di: {OUTPUT_FILE}")


if __name__ == "__main__":
    run_experiment()
    