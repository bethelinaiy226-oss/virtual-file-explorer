Nama	: Arista Imanuela Berutu

NIM	: 1519625011

|File/function|Tools dan prompt persis|Output AI|Kesalahan atau keterbatasan (input, expected vs. actual)|Perubahan kalian (commit subject)|Verifikasi|
|-|-|-|-|-|-|
|structures/bst.py / desain key & validasi nama|<chatgpt>; "Rancanganku: satu BST per folder dengan key = name (case-sensitive), perbandingan string berdasarkan urutan leksikografis, dan duplikat ditolak dengan mengembalikan False. Untuk nama seperti 'File', 'file', 'file ', dan nama kosong, edge case apa saja yang perlu kuwaspadai pada desain ini? Sebutkan kasusnya saja, jangan beri kode."|Daftar edge case (perbedaan kapitalisasi, trailing/leading space, string kosong) tanpa kode|Hanya berupa daftar kasus potensial, belum memeriksa aturan validasi nama pada command lain|Add BSTNode, insert, and search in bst.py|Aturan perbandingan dan penolakan duplikat dicocokkan dengan alur BST.|
|structures/bst.py / BST.insert, BST.search|<chatgpt>; "Ini BSTNode, BST.insert, dan BST.search milikku: [
class BSTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key, value):
        new_node = BSTNode(key, value)

        if self.root is None:
            self.root = new_node
            return True

        current = self.root

        while True:
            if key == current.key:
                return False

            elif key < current.key:
                if current.left is None:
                    current.left = new_node
                    return True
                current = current.left

            else:
                if current.right is None:
                    current.right = new_node
                    return True
                current = current.right

    def search(self, key):
        current = self.root

        while current is not None:
            if key == current.key:
                return current.value

            elif key < current.key:
                current = current.left

            else:
                current = current.right

        return None]. Dugaanku, kalau node ditemukan tetapi value-nya memang None, pemanggil search("x") tidak bisa membedakan antara node tidak ditemukan dan value yang bernilai None. Benar atau ada celah asumsi lain pada alur insert/search ini? Sebutkan poinnya saja, jangan tulis ulang kodenya."|Konfirmasi ambiguitas None saat value bernilai None dan catatan asumsi insert/search tanpa kode baru|Belum ada error aktual pada uji dasar docs, src, app, tmp, bin; ambiguitas None baru muncul jika value=None disimpan|Add BSTNode, insert, and search in bst.py|Uji manual insert (docs, src, app, tmp, bin + duplikat False) dan search (ada vs tidak ada) berhasil|
|||||||
|||||||



Nama	: Bethelina Imanuella Yesaya

NIM	: 1519625014

|File/function|Tools dan prompt persis|Output AI|Kesalahan atau keterbatasan (input, expected vs. actual)|Perubahan kalian (commit subject)|Verifikasi|
|-|-|-|-|-|-|
|||||||
|||||||
|||||||
|||||||
