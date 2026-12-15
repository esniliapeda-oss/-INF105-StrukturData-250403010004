LAPORAN PRAKTIKUM 10
Binary Search Tree (BST)
Identitas Mahasiswa
- Nama: ESNILIA HORI PEDA
- NIM:  250403010004
- Kelas: A
- Program Studi: Teknik Informatika
- Mata Kuliah: Struktur Data
- Dosen Pengampu:ABDUL AZIZ M.Kom
Analisis 1 — In-Order Traversal


## Dokumentasi Hasil Praktikum
Tangkapan layar (screenshot) hasil eksekusi program dan unittest.
![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)
Pertanyaan:

Mengapa operasi inorder_traversal() pada struktur Binary Search Tree selalu menghasilkan urutan elemen dari kecil ke besar (ascending), terlepas dari bagaimana urutan data tersebut pertama kali disisipkan?

Jawaban:

Karena Binary Search Tree (BST) memiliki aturan penyimpanan data, yaitu nilai yang lebih kecil dari simpul utama akan ditempatkan di sebelah kiri, sedangkan nilai yang lebih besar akan ditempatkan di sebelah kanan.

Pada proses inorder_traversal(), data dikunjungi menggunakan urutan Left – Node – Right (L-N-R), yaitu mengunjungi simpul kiri terlebih dahulu, kemudian simpul utama, dan terakhir simpul kanan.

Dengan aturan tersebut, nilai yang lebih kecil akan selalu dibaca terlebih dahulu, kemudian nilai utama, dan diikuti nilai yang lebih besar. Proses ini berlaku pada seluruh simpul dalam pohon.

Oleh karena itu, hasil inorder_traversal() akan selalu menghasilkan data yang terurut dari nilai terkecil hingga terbesar (ascending), meskipun urutan data saat pertama kali dimasukkan berbeda-beda.
Analisis 2 — In-Order Successor dan In-Order Predecessor
Pertanyaan:

Jelaskan pengertian In-Order Successor dan In-Order Predecessor serta mengapa penggantian menggunakan salah satunya tetap menjaga properti Binary Search Tree (BST) ketika menghapus simpul yang memiliki dua anak.

Jawaban:

In-Order Successor adalah simpul yang memiliki nilai terkecil pada subtree kanan dari simpul yang akan dihapus. Letaknya berada pada simpul paling kiri di subtree kanan.

In-Order Predecessor adalah simpul yang memiliki nilai terbesar pada subtree kiri dari simpul yang akan dihapus. Letaknya berada pada simpul paling kanan di subtree kiri.

Penggantian menggunakan In-Order Successor maupun In-Order Predecessor tetap menjaga properti Binary Search Tree (BST). Hal ini karena In-Order Successor merupakan nilai terkecil pada subtree kanan, sedangkan In-Order Predecessor merupakan nilai terbesar pada subtree kiri.

Keduanya memenuhi aturan BST, yaitu seluruh nilai di subtree kiri harus lebih kecil dan seluruh nilai di subtree kanan harus lebih besar daripada nilai simpul pengganti.

Dengan demikian, proses penghapusan simpul yang memiliki dua anak tetap mempertahankan urutan dan validitas struktur Binary Search Tree.

### Pertanyaan Analisis 3

**Jelaskan mengapa pustaka standar modern seperti std::map di C++ dan TreeMap di Java lebih memilih menggunakan Red-Black Tree dibandingkan AVL Tree untuk struktur penyimpanan key-value umum, meskipun pencarian pada AVL Tree sedikit lebih cepat!**

**Jawaban:**

Red-Black Tree lebih banyak dipilih karena memiliki keseimbangan yang baik antara operasi pencarian, penyisipan, dan penghapusan data. Meskipun AVL Tree memiliki pencarian yang sedikit lebih cepat karena struktur pohonnya lebih seimbang, AVL Tree membutuhkan proses rotasi yang lebih sering ketika terjadi perubahan data.

Sebaliknya, Red-Black Tree memiliki aturan keseimbangan yang lebih fleksibel sehingga proses penyisipan dan penghapusan biasanya membutuhkan lebih sedikit rotasi. Hal ini membuat Red-Black Tree lebih efisien untuk penggunaan umum, terutama ketika data sering ditambahkan atau dihapus.

Oleh karena itu, Red-Black Tree dianggap lebih cocok untuk struktur penyimpanan key-value seperti `std::map` pada C++ dan `TreeMap` pada Java karena mampu memberikan performa yang stabil dengan kompleksitas operasi O(log N).