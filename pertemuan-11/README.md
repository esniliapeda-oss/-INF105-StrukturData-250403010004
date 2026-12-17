# LAPORAN PRAKTIKUM 11
# IMPLEMENTASI GRAPH (GRAF)

Nama: Esnilia Hori Peda 
 NIM | 250403010004
 Kelas  A 
 
 Mata Kuliah  Struktur Data 


## 2. Hasil Eksekusi Program

### A. Screenshot Hasil Eksekusi Program

Masukkan screenshot hasil menjalankan program `praktikum_11.py` di bawah ini.

Hasil Eksekusi Program
![alt text](<WhatsApp Image 2026-12-17 at 11.12.47.jpeg>)

### B. Screenshot Hasil Unittest

Masukkan screenshot hasil pengujian menggunakan perintah:

```bash
python -m unittest test_praktikum_11.py -v
```

![![alt text](image.png)](screenshot_unittest.png)

## 3. Jawaban Pertanyaan Analisis

### Analisis 1

Pada graf tak berarah (*undirected*), matriks memiliki pola simetris terhadap diagonal utama. Artinya, nilai pada posisi baris ke-i dan kolom ke-j sama dengan nilai pada posisi baris ke-j dan kolom ke-i. Hal ini terjadi karena hubungan antar simpul berlaku dua arah.

Jika parameter `directed=True` diaktifkan, pola simetri tersebut dapat berubah karena hubungan antar simpul hanya berlaku satu arah. Jadi, jika terdapat sisi dari simpul 0 ke simpul 1, belum tentu terdapat sisi dari simpul 1 ke simpul 0.

### Analisis 2

Pada implementasi BFS, perintah `visited.add(neighbor)` harus dilakukan saat simpul dimasukkan ke dalam queue (*enqueue*) agar simpul tersebut langsung ditandai sebagai sudah dikunjungi.

Hal ini bertujuan untuk mencegah simpul yang sama dimasukkan ke dalam queue berulang kali ketika memiliki hubungan dengan beberapa simpul lain.

Jika penandaan dilakukan saat simpul dikeluarkan dari queue (*dequeue*), simpul yang belum dikeluarkan masih dianggap belum dikunjungi. Akibatnya, simpul tersebut bisa dimasukkan kembali oleh simpul lain yang terhubung dengannya.

Jadi, penandaan saat enqueue membuat proses BFS lebih efisien, menghindari pengulangan, dan memastikan setiap simpul hanya diproses satu kali.

### Analisis 3

**Mengapa algoritma BFS selalu menjamin ditemukannya jalur terpendek berdasarkan jumlah hop?**

BFS (*Breadth-First Search*) menjamin jalur terpendek berdasarkan jumlah hop karena algoritma ini menelusuri simpul secara bertahap berdasarkan tingkat jaraknya. BFS akan mengunjungi semua simpul yang memiliki jarak 1 hop terlebih dahulu, kemudian 2 hop, 3 hop, dan seterusnya.

Dengan menggunakan antrean (*Queue*) yang memiliki prinsip FIFO (*First In, First Out*), simpul yang ditemukan lebih dahulu akan diproses lebih dahulu. Oleh karena itu, ketika BFS menemukan simpul tujuan, jalur yang ditemukan merupakan jalur dengan jumlah hop paling sedikit, selama setiap sisi graf memiliki bobot yang sama.

**Kesimpulan:** BFS cocok digunakan untuk mencari rute terpendek berdasarkan jumlah pemberhentian atau hop pada graf tidak berbobot.