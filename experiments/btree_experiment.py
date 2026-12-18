import sys
import random
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from structures.btree import BTree

DATA_SIZE = 1000
ORDERS = [3, 16, 128]
SEED = 42
RANGE_WIDTHS = [10, 100, 500]
RANGE_QUERY_COUNT = 50
OUTPUT_FILE = ROOT_DIR / "experiments" / "output" / "btree_results.txt"


def get_stats(values):
    return {
        "average": sum(values) / len(values),
        "minimum": min(values),
        "maximum": max(values),
    }


def run_experiment():
    rng = random.Random(SEED)

    records = [(i, i) for i in range(DATA_SIZE)]

    insertion_order = records.copy()
    rng.shuffle(insertion_order)

    existing_queries = records.copy()
    rng.shuffle(existing_queries)

    missing_queries = [
        (i, -1)
        for i in range(0, DATA_SIZE, 10)
    ]

    range_starts = [
        [rng.randint(0, DATA_SIZE - 1 - width) for _ in range(RANGE_QUERY_COUNT)]
        for width in RANGE_WIDTHS
    ]

    output = []

    output.append("EKSPERIMEN PENGARUH ORDER B-TREE")
    output.append("=" * 55)
    output.append(f"Jumlah data       : {DATA_SIZE}")
    output.append(f"Random seed       : {SEED}")
    output.append(f"Jumlah query ada  : {len(existing_queries)}")
    output.append(f"Jumlah query tidak ada: {len(missing_queries)}")
    output.append("Metrik: jumlah node B-Tree yang dikunjungi")
    output.append(f"Query range (find): {RANGE_QUERY_COUNT} query per lebar {RANGE_WIDTHS}")
    output.append("")

    for order in ORDERS:
        tree = BTree(order=order)

        for size, node_id in insertion_order:
            tree.insert(size, node_id)

        tree.validate()

        successful_visits = []

        for size, node_id in existing_queries:
            found = tree.contains(size, node_id)

            assert found is True
            successful_visits.append(tree.last_visited)

        failed_visits = []

        for size, node_id in missing_queries:
            found = tree.contains(size, node_id)

            assert found is False
            failed_visits.append(tree.last_visited)

        range_results = []

        for width, starts in zip(RANGE_WIDTHS, range_starts):
            range_visits = []

            for low in starts:
                high = low + width
                hits = tree.range_search(low, high)

                assert hits == [(s, s) for s in range(low, high + 1)]
                range_visits.append(tree.last_visited)

            range_results.append((width, get_stats(range_visits)))

        success = get_stats(successful_visits)
        failure = get_stats(failed_visits)

        output.append(f"ORDER {order}")
        output.append("-" * 55)
        output.append(f"Jumlah node B-Tree : {tree.node_count()}")
        output.append(f"Height             : {tree.height()}")
        output.append(f"Search berhasil    : {len(successful_visits)} kali")
        output.append(f"Rata-rata visited  : {success['average']:.2f}")
        output.append(f"Visited minimum    : {success['minimum']}")
        output.append(f"Visited maksimum   : {success['maximum']}")
        output.append(f"Search gagal       : {len(failed_visits)} kali")
        output.append(f"Rata-rata visited  : {failure['average']:.2f}")

        for width, stats in range_results:
            output.append(
                f"Find rentang {width:<4} ({width + 1} hasil): "
                f"rata-rata {stats['average']:.2f}, "
                f"min {stats['minimum']}, maks {stats['maximum']} node"
            )
            
        output.append("")

    output.append("Catatan:")
    output.append("Visited menghitung jumlah node B-Tree yang diperiksa selama satu operasi pencarian.")

    report = "\n".join(output)

    output_path = OUTPUT_FILE
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report + "\n", encoding="utf-8")

    print(report)
    print(f"\nHasil disimpan di: {output_path.resolve()}")


if __name__ == "__main__":
    run_experiment()
