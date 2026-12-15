<<<<<<< HEAD

=======
>>>>>>> 006d1061c1a9e445a280b8717eb06e4e27633714
# MODUL PRAKTIKUM 09
## Konstruksi Binary Tree Kustom & Algoritma Traversal (DFS & BFS)

### A. IDENTITAS MAHASISWA

<<<<<<< HEAD
- Nama       : [Esnilia Hori Peda]
- NIM        : [250403010004]
- Kelas      : [A]
- Mata Kuliah: Struktur Data
- Modul      : Praktikum 09

---

### B. HASIL PENGUJIAN PROGRAM

Pengujian dilakukan menggunakan perintah:

`python -m unittest -v test_praktikum_09.py`

Hasil pengujian:
- Test Structural Properties : OK
- Test DFS Traversals        : OK
- Test BFS Traversal         : OK
- Test Tree Reconstruction  : OK

Kesimpulan:
Seluruh pengujian berhasil dijalankan dengan hasil OK. Hal ini menunjukkan bahwa fungsi Binary Tree, DFS, BFS, dan rekonstruksi pohon berjalan sesuai dengan hasil yang diharapkan.

### C. JAWABAN PERTANYAAN ANALISIS

#### 1. Pertanyaan Analisis 1

Berdasarkan pohon yang telah dibangun, pohon tersebut bukan termasuk Full Binary Tree, Complete Binary Tree, maupun Perfect Binary Tree. Pohon tersebut juga bukan Skewed Binary Tree.

Alasannya:
- Bukan Full Binary Tree karena simpul C hanya memiliki satu anak, yaitu F.
- Bukan Complete Binary Tree karena posisi simpul pada tingkat terakhir tidak terisi secara berurutan dari kiri ke kanan.
- Bukan Perfect Binary Tree karena tidak semua simpul internal memiliki dua anak.
- Bukan Skewed Binary Tree karena pohon memiliki percabangan ke kiri dan ke kanan.

Jadi, pohon tersebut merupakan Binary Tree biasa yang tidak termasuk keempat kategori tersebut.

#### 2. Pertanyaan Analisis 2

Algoritma Post-Order Traversal (Left, Right, Node) digunakan untuk menghitung ukuran total folder atau menghapus direktori karena algoritma ini memproses anak terlebih dahulu sebelum simpul induknya.

Dalam penghitungan ukuran folder, seluruh file dan subfolder harus dihitung terlebih dahulu agar ukuran total folder dapat diperoleh dengan benar.

Begitu juga dalam penghapusan direktori, file dan subfolder harus dihapus terlebih dahulu sebelum folder induknya dihapus.

Jika menggunakan Pre-Order, simpul induk diproses terlebih dahulu sebelum anak-anaknya. Hal tersebut dapat menyebabkan penghitungan belum lengkap atau folder induk diproses sebelum isi di dalamnya selesai ditangani.

Oleh karena itu, Post-Order lebih tepat digunakan untuk kedua proses tersebut.

#### 3. Pertanyaan Analisis 3

Tidak. Sebuah Binary Tree tidak selalu dapat direkonstruksi secara unik jika hanya memiliki urutan Pre-Order dan Post-Order tanpa In-Order.

Contohnya terdapat dua pohon berbeda:

Pohon pertama:

    A
   /
  B

Pohon kedua:

    A
     \
      B

Kedua pohon tersebut memiliki urutan Pre-Order yang sama, yaitu [A, B], dan urutan Post-Order yang sama, yaitu [B, A].

Namun, posisi simpul B berbeda. Pada pohon pertama B berada di sebelah kiri, sedangkan pada pohon kedua B berada di sebelah kanan.

Jadi, urutan Pre-Order dan Post-Order saja tidak cukup untuk menentukan bentuk Binary Tree secara unik.
=======
- **Nama:** Esnilia Hori Peda
- **NIM:** 250403010004
- **Kelas:** A
- **Mata Kuliah:** Struktur Data
- **Modul:** Praktikum 09

---

## B. Hasil Eksekusi Program

![Hasil Program](pertemuan-09/screenshots/hasil-program.png)

## C. Hasil Pengujian Unittest

![Hasil Unittest](pertemuan-09/screenshots/hasil-unittest.png)

Pengujian dilakukan menggunakan perintah berikut melalui terminal Visual Studio Code:

```bash
python -m unittest -v test_praktikum_09.py
```

Hasil pengujian:

| No. | Pengujian | Hasil |
|---|---|---|
| 1 | Test Structural Properties | OK |
| 2 | Test DFS Traversals | OK |
| 3 | Test BFS Traversal | OK |
| 4 | Test Tree Reconstruction | OK |

Berdasarkan hasil tersebut, seluruh pengujian berhasil dijalankan tanpa ditemukan kesalahan.

**Penjelasan hasil pengujian:**

1. **Structural Properties:** Program berhasil menghitung tinggi pohon sebanyak 2, jumlah seluruh simpul sebanyak 6, dan jumlah simpul daun sebanyak 3.
2. **DFS Traversals:** Program berhasil menjalankan Pre-Order, In-Order, dan Post-Order dengan urutan yang benar.
3. **BFS Traversal:** Program berhasil mengunjungi simpul berdasarkan tingkat menggunakan LinkedQueue.
4. **Tree Reconstruction:** Program berhasil membangun kembali Binary Tree menggunakan urutan Pre-Order dan In-Order.

**Kesimpulan Hasil Pengujian:**

Berdasarkan pengujian menggunakan unittest, seluruh empat pengujian berhasil dijalankan dengan hasil OK. Hal ini menunjukkan bahwa fungsi Binary Tree, DFS, BFS, dan rekonstruksi pohon telah berjalan sesuai dengan hasil yang diharapkan.

#### Screenshot Hasil Praktikum

**1. Hasil Eksekusi Program**

![Hasil Eksekusi Program](screenshot_program.png)

**2. Hasil Pengujian Unittest**

![Hasil Pengujian Unittest](screenshot_unittest.png)

---

### C. JAWABAN PERTANYAAN ANALISIS

#### 1. Berdasarkan pohon yang telah dibangun, termasuk kategori apakah pohon tersebut (Full, Complete, Perfect, atau Skewed Binary Tree)? Jelaskan alasan teknisnya!

**Jawaban:**

Berdasarkan struktur Binary Tree yang telah saya buat pada praktikum ini, pohon tersebut tidak termasuk ke dalam kategori Full Binary Tree, Complete Binary Tree, Perfect Binary Tree, maupun Skewed Binary Tree.

Berikut merupakan gambaran struktur pohon yang saya buat:

```text
             A
           /   \
          B     C
         / \     \
        D   E     F
```

Keterangan:
- A merupakan Root atau simpul utama.
- B merupakan anak kiri dari A.
- C merupakan anak kanan dari A.
- D dan E merupakan anak dari B.
- F merupakan anak kanan dari C.
- Simpul C tidak memiliki anak kiri.

Alasan pohon tersebut tidak termasuk keempat kategori tersebut adalah sebagai berikut:

**a. Bukan Full Binary Tree**

Full Binary Tree merupakan pohon biner yang setiap simpulnya hanya boleh memiliki dua anak atau tidak memiliki anak sama sekali.

Pada pohon yang saya buat, simpul C hanya memiliki satu anak, yaitu F. Hal tersebut tidak memenuhi ketentuan Full Binary Tree karena terdapat simpul yang hanya mempunyai satu anak.

**b. Bukan Complete Binary Tree**

Complete Binary Tree merupakan pohon biner yang seluruh tingkatnya terisi penuh, kecuali tingkat paling bawah. Pada tingkat paling bawah, simpul harus diisi secara berurutan dari sebelah kiri terlebih dahulu.

Pada pohon yang saya buat, posisi anak kiri dari simpul C masih kosong, sedangkan posisi anak kanannya sudah terisi oleh F. Hal ini menyebabkan susunan simpul tidak memenuhi aturan Complete Binary Tree.

**c. Bukan Perfect Binary Tree**

Perfect Binary Tree merupakan pohon biner yang setiap simpul internalnya memiliki dua anak dan seluruh simpul daun berada pada tingkat yang sama.

Pada pohon yang saya buat, simpul C hanya memiliki satu anak, yaitu F. Selain itu, simpul D dan E berada pada tingkat yang berbeda dengan F. Oleh karena itu, pohon tersebut bukan Perfect Binary Tree.

**d. Bukan Skewed Binary Tree**

Skewed Binary Tree merupakan pohon biner yang setiap simpulnya hanya memiliki satu anak sehingga bentuknya memanjang ke satu arah, baik ke kiri maupun ke kanan.

Pada pohon yang saya buat, simpul A memiliki dua anak, yaitu B dan C. Simpul B juga memiliki dua anak, yaitu D dan E. Dengan demikian, pohon tersebut bukan Skewed Binary Tree.

**Kesimpulan Analisis 1:**

Berdasarkan penjelasan tersebut, pohon yang saya buat merupakan Binary Tree biasa yang tidak memenuhi karakteristik Full, Complete, Perfect, maupun Skewed Binary Tree. Hal ini disebabkan oleh adanya simpul yang hanya mempunyai satu anak serta susunan simpul pada tingkat terakhir yang tidak memenuhi aturan Complete Binary Tree.

---

#### 2. Mengapa algoritma penghitungan ukuran total folder atau penghapusan direktori di sistem operasi wajib menggunakan pola Post-Order Traversal (LRN) dan bukan Pre-Order?

**Jawaban:**

Post-Order Traversal merupakan metode penelusuran Binary Tree yang menggunakan urutan Left, Right, Node (LRN). Artinya, proses dimulai dengan mengunjungi anak sebelah kiri, dilanjutkan ke anak sebelah kanan, kemudian mengunjungi simpul induk.

Menurut saya, metode Post-Order sangat sesuai digunakan untuk menghitung ukuran total folder dan menghapus direktori karena kedua proses tersebut membutuhkan penyelesaian bagian anak terlebih dahulu sebelum bagian induknya diproses.

Contohnya dapat dilihat pada struktur direktori dalam soal praktikum ini:

```text
             Root
            /    \
       Dokumen   Media
        /   \       \
 Skripsi  Laporan  Video
  2400 KB  600 KB  15000 KB
```

Untuk mendapatkan ukuran total folder Root, saya harus menghitung ukuran file dan subfolder terlebih dahulu.

Perhitungannya adalah:

- Folder Dokumen = 2.400 KB + 600 KB = 3.000 KB.
- Folder Media = 15.000 KB.
- Folder Root = 3.000 KB + 15.000 KB = 18.000 KB.

Jadi, total ukuran seluruh folder Root adalah **18.000 KB**.

**Alasan menggunakan Post-Order Traversal:**

1. **Menghitung ukuran total folder**

   Seluruh file dan subfolder harus dihitung terlebih dahulu. Setelah ukuran setiap bagian diketahui, hasilnya dapat dijumlahkan untuk mendapatkan ukuran total folder induk.

2. **Menghapus direktori**

   Isi folder harus dihapus terlebih dahulu sebelum folder induknya dihapus. Dengan demikian, tidak ada isi folder yang tertinggal ketika folder induk diproses.

3. **Menghindari kesalahan pemrosesan**

   Post-Order memastikan bahwa seluruh bagian di bawah suatu simpul sudah selesai diproses sebelum simpul induknya ditangani.

**Mengapa bukan Pre-Order Traversal?**

Pre-Order Traversal menggunakan urutan Node, Left, Right (NLR), yaitu mengunjungi simpul induk terlebih dahulu sebelum anak-anaknya.

Urutan tersebut kurang sesuai untuk penghitungan ukuran total folder karena ukuran subfolder harus diketahui terlebih dahulu sebelum menghitung ukuran folder induk.

Pre-Order sebenarnya dapat digunakan untuk beberapa proses pengolahan direktori. Namun, untuk penghitungan dari anak ke induk dan penghapusan dari bagian terdalam, Post-Order lebih tepat digunakan.

**Kesimpulan Analisis 2:**

Post-Order Traversal merupakan metode yang paling sesuai untuk penghitungan ukuran total folder dan penghapusan direktori karena memproses simpul anak terlebih dahulu sebelum simpul induk. Dengan urutan tersebut, seluruh bagian dapat diselesaikan terlebih dahulu sehingga proses penghitungan dan penghapusan dapat berjalan dengan benar.

---

#### 3. Dapatkah sebuah Binary Tree direkonstruksi secara unik jika kita hanya memiliki urutan Pre-Order dan Post-Order tanpa In-Order? Berikan contoh dua pohon berbeda yang memiliki urutan Pre-Order dan Post-Order yang sama!

**Jawaban:**

Menurut saya, sebuah Binary Tree tidak selalu dapat direkonstruksi secara unik apabila hanya diketahui urutan Pre-Order dan Post-Order tanpa adanya urutan In-Order.

Hal ini karena Pre-Order dan Post-Order saja belum tentu memberikan informasi yang cukup untuk mengetahui posisi setiap simpul, terutama ketika terdapat simpul yang hanya memiliki satu anak.

Berikut adalah dua contoh struktur pohon yang berbeda, tetapi mempunyai urutan traversal yang sama.

**a. Pohon pertama**

Pada pohon pertama, simpul A merupakan root dan mempunyai satu anak, yaitu B yang berada di sebelah kiri.

```text
       A
      /
     B
```

Hasil traversal:
- Pre-Order: A, B
- Post-Order: B, A

**b. Pohon kedua**

Pada pohon kedua, simpul A juga merupakan root, tetapi simpul B berada di sebelah kanan.

```text
       A
        \
         B
```

Hasil traversal:
- Pre-Order: A, B
- Post-Order: B, A

**Perbandingan kedua pohon:**

1. Keduanya memiliki simpul yang sama, yaitu A dan B.
2. Keduanya menghasilkan urutan Pre-Order yang sama, yaitu A, B.
3. Keduanya menghasilkan urutan Post-Order yang sama, yaitu B, A.
4. Namun, struktur pohonnya berbeda karena posisi B pada pohon pertama berada di sebelah kiri, sedangkan pada pohon kedua berada di sebelah kanan.

**Mengapa In-Order diperlukan?**

In-Order Traversal menggunakan urutan Left, Node, Right (LNR). Urutan ini memberikan informasi tambahan mengenai posisi simpul sebelah kiri dan sebelah kanan terhadap simpul induknya.

Dengan menggabungkan Pre-Order dan In-Order, struktur Binary Tree dapat direkonstruksi secara unik apabila setiap nilai simpul berbeda.

**Kesimpulan Analisis 3:**

Binary Tree tidak selalu dapat direkonstruksi secara unik jika hanya menggunakan Pre-Order dan Post-Order. Hal ini karena kedua metode tersebut tidak selalu memberikan informasi yang cukup untuk menentukan posisi anak kiri dan anak kanan. Oleh karena itu, diperlukan urutan In-Order sebagai informasi tambahan agar struktur pohon dapat dibangun kembali secara tepat dan unik, dengan asumsi setiap simpul memiliki nilai yang berbeda.
>>>>>>> 006d1061c1a9e445a280b8717eb06e4e27633714

---

### D. KESIMPULAN

<<<<<<< HEAD
Berdasarkan praktikum yang telah dilakukan, dapat disimpulkan bahwa Binary Tree dapat dibangun menggunakan kelas TreeNode dan BinaryTree.

Algoritma DFS terdiri dari Pre-Order, In-Order, dan Post-Order, sedangkan BFS menggunakan Level-Order dengan bantuan LinkedQueue.

Selain itu, praktikum ini juga mempelajari perhitungan properti pohon, rekonstruksi Binary Tree, dan pengujian otomatis menggunakan unittest.
=======
Berdasarkan kegiatan praktikum pertemuan 09 yang telah saya lakukan, saya dapat memahami bahwa Binary Tree merupakan salah satu struktur data non-linier yang memiliki hubungan antara simpul induk (parent) dan simpul anak (child). Struktur ini dapat digunakan untuk menyimpan dan mengelola data secara bertingkat atau hierarkis.

Dalam praktikum ini, saya telah mempelajari cara membangun kelas TreeNode dan BinaryTree menggunakan bahasa pemrograman Python. Selain itu, saya juga mempelajari cara menghitung beberapa properti struktural pohon, seperti tinggi pohon, jumlah seluruh simpul, dan jumlah simpul daun.

Saya juga berhasil mempelajari dan mengimplementasikan algoritma Depth-First Search (DFS) yang terdiri dari tiga metode, yaitu Pre-Order, In-Order, dan Post-Order. Ketiga metode tersebut mempunyai urutan penelusuran yang berbeda dalam mengunjungi setiap simpul pada Binary Tree.

Selain DFS, saya juga mempelajari Breadth-First Search (BFS) atau Level-Order Traversal yang digunakan untuk mengunjungi simpul berdasarkan tingkatnya. Dalam implementasinya, BFS menggunakan LinkedQueue kustom dari file custom_queue.py untuk membantu proses penyimpanan dan pengambilan simpul selama penelusuran berlangsung.

Selanjutnya, saya juga mempelajari proses rekonstruksi Binary Tree menggunakan dua urutan traversal, yaitu Pre-Order dan In-Order. Proses tersebut menunjukkan bahwa suatu pohon dapat dibangun kembali berdasarkan informasi urutan kunjungan simpul yang tersedia, selama nilai setiap simpul berbeda.

Pada bagian akhir praktikum, saya melakukan pengujian otomatis menggunakan unittest untuk memeriksa seluruh fungsi yang telah dibuat. Berdasarkan hasil pengujian, seluruh empat pengujian berhasil dijalankan dengan hasil OK.

Dengan adanya praktikum ini, saya menjadi lebih memahami cara kerja Binary Tree, perbedaan metode DFS dan BFS, penggunaan LinkedQueue dalam proses penelusuran, serta pentingnya pengujian program untuk memastikan setiap fungsi berjalan sesuai dengan yang diharapkan.

Secara keseluruhan, praktikum pertemuan 09 memberikan pemahaman dan pengalaman dalam membangun, mengelola, menelusuri, serta menguji struktur data Binary Tree menggunakan bahasa pemrograman Python.
>>>>>>> 006d1061c1a9e445a280b8717eb06e4e27633714
