# CLI Virtual File Explorer
File explorer in-memory untuk memenuhi tugas akhir mata kuliah Algoritma dan Struktur Data.
Program tidak membaca atau mengubah disk asli. Semua file, folder, dan symlink hanyalah objek Python di RAM dan hilang saat program ditutup.

Keempat struktur data diimplementasikan sendiri:

| Struktur data | Peran |
|---|---|
| Hash table | full path -> Node (`stat`, `cd`, deteksi nama duplikat) |
| BST | isi folder terurut berdasarkan nama (`ls`, `tree`) |
| B-tree | index global ukuran file, key = (size, node ID) (`find`) |
| Directed graph | edge `CONTAINMENT` (folder -> isi) dan `SYMLINK` (link -> target) |

## Persyaratan

- Python 3.8 atau lebih baru
- `pytest` hanya untuk menjalankan tes: `pip install pytest`

## Cara menjalankan

Semua perintah dijalankan dari folder root repo.

```bash
python main.py              # B-tree order default 16
python main.py --order 3    # order B-tree lain (minimal 3)
pytest                      # semua tes
python experiments/bst_experiment.py     # eksperimen 1
python experiments/btree_experiment.py   # eksperimen 2
```

## Command

| Command | Perilaku |
|---|---|
| `mkdir <name>` | Membuat folder; nama duplikat ditolak |
| `touch <name> --size <n>` | Membuat file berukuran n; nama duplikat ditolak |
| `cd [path]` | Berpindah folder; path relatif/absolut, mendukung `.` dan `..`, dan mengikuti symlink ke folder |
| `ls [path]` | Isi folder terurut berdasarkan nama |
| `pwd` | Lokasi saat ini |
| `stat <path>` | Informasi node lewat lookup hash table |
| `ln <target> <name>` | Membuat symlink; target harus ada |
| `tree [--follow-links] [path]` | Menampilkan pohon; cycle ditandai `[cycle]`, link putus `[broken]` |
| `find --size <min>..<max>` | Range search inklusif di B-tree, menampilkan jumlah node yang dikunjungi |
| `rm <path>` | Menghapus file, link, atau folder kosong; semua index diperbarui |
| `check` | Memeriksa apakah hash table, BST, B-tree, dan graph saling konsisten |
| `help`, `exit` | Bantuan dan keluar |

Nama yang mengandung spasi ditulis dengan tanda kutip, misalnya `mkdir "my folder"`.

## Contoh sesi

```text
/ $ mkdir docs
/ $ cd docs
/docs $ touch a.txt --size 500
/docs $ touch b.txt --size 2048
/docs $ ln / ke_root
/docs $ find --size 400..1000
/docs/a.txt (500)
-- 1 hasil, 1 node B-tree dikunjungi
/docs $ cd /
/ $ tree --follow-links
/
`-- docs/
    |-- a.txt (500)
    |-- b.txt (2048)
    `-- ke_root -> / [cycle]
/ $ rm /docs/a.txt
/ $ rm docs
Error: Folder tidak kosong, hapus isinya terlebih dahulu
```

## Struktur proyek

```text
virtual-file-explorer/
├── main.py
├── node.py
├── filesystem/
│   └── explorer.py
├── structures/
│   ├── hash_table.py
│   ├── bst.py
│   ├── btree.py
│   └── graph.py
├── tests/
│   ├── test_hash.py
│   ├── test_bst.py
│   ├── test_btree.py
│   └── test_graph.py
├── experiments/
│   ├── bst_experiment.py
│   ├── btree_experiment.py
│   └── output/
├── AI_DISCLOSURE.md
└── README.md
```

## Anggota kelompok

- **Arista Imanuela Berutu**: BST, directed graph, FileSystem, CLI, eksperimen BST
- **Bethelina Imanuella Yesaya**: hash table, B-tree, Node, tes integrasi, eksperimen B-tree

Video demo: https://youtu.be/xy1UCX2_sGY?si=LZKY11yq978pjMPg
