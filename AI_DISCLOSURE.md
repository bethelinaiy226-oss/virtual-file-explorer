Nama	: Arista Imanuela Berutu

NIM	: 1519625011

|File/function|Tools dan prompt persis|Output AI|Kesalahan atau keterbatasan (input, expected vs. actual)|Perubahan kalian (commit subject)|Verifikasi|
|-|-|-|-|-|-|
|structures/bst.py / desain key & validasi nama|ChatGPT; "Rancanganku: satu BST per folder dengan key = name (case-sensitive), perbandingan string berdasarkan urutan leksikografis, dan duplikat ditolak dengan mengembalikan False. Untuk nama seperti 'File', 'file', 'file ', dan nama kosong, edge case apa saja yang perlu kuwaspadai pada desain ini? Sebutkan kasusnya saja, jangan beri kode."|Daftar edge case (perbedaan kapitalisasi, trailing/leading space, string kosong) tanpa kode|Hanya berupa daftar kasus potensial, belum memeriksa aturan validasi nama pada command lain|Add BSTNode, insert, and search in bst.py|Aturan perbandingan dan penolakan duplikat dicocokkan dengan alur BST.|
|structures/bst.py / BST.insert, BST.search|ChatGPT; "Ini BSTNode, BST.insert, dan BST.search milikku:<br><pre>class BSTNode:<br>    def __init__(self, key, value):<br>        self.key = key<br>        self.value = value<br>        self.left = None<br>        self.right = None<br><br>class BST:<br>    def __init__(self):<br>        self.root = None<br><br>    def insert(self, key, value):<br>        new_node = BSTNode(key, value)<br>        if self.root is None:<br>            self.root = new_node<br>            return True<br>        current = self.root<br>        while True:<br>            if key == current.key:<br>                return False<br>            elif key < current.key:<br>                if current.left is None:<br>                    current.left = new_node<br>                    return True<br>                current = current.left<br>            else:<br>                if current.right is None:<br>                    current.right = new_node<br>                    return True<br>                current = current.right<br><br>    def search(self, key):<br>        current = self.root<br>        while current is not None:<br>            if key == current.key:<br>                return current.value<br>            elif key < current.key:<br>                current = current.left<br>            else:<br>                current = current.right<br>        return None</pre>Dugaanku, kalau node ditemukan tetapi value-nya memang None, pemanggil search("x") tidak bisa membedakan antara node tidak ditemukan dan value yang bernilai None. Benar atau ada celah asumsi lain pada alur insert/search ini? Sebutkan poinnya saja, jangan tulis ulang kodenya."|Konfirmasi ambiguitas None saat value bernilai None dan catatan asumsi insert/search tanpa kode baru|Belum ada error aktual pada uji dasar docs, src, app, tmp, bin; ambiguitas None baru muncul jika value=None disimpan|Add BSTNode, insert, and search in bst.py|Uji manual insert (docs, src, app, tmp, bin + duplikat False) dan search (ada vs tidak ada) berhasil|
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