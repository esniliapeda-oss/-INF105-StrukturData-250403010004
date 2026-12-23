# PRAKTIKUM 12 – HEAP DAN PRIORITY QUEUE

NAMA: ESNILIA HORI PEDA
NIM: 250403010004
KELAS: A

hasil eksikusi program:
![alt text](hasil-eksikusi-program.png)

hasil Unittest
![alt text](<hasil-unittest copy.png>)


## A. Analisis 1

**Pertanyaan:**

Mengapa struktur Binary Heap sangat ideal direpresentasikan menggunakan Array 1D tanpa pointer (left/right) seperti pada Binary Search Tree?

**Jawaban:**

Binary Heap sangat ideal direpresentasikan menggunakan Array 1D karena bentuk strukturnya berupa *Complete Binary Tree*, yaitu pohon biner yang setiap levelnya terisi penuh, kecuali level terakhir yang diisi dari kiri ke kanan. Dengan bentuk tersebut, posisi setiap parent dan child dapat ditentukan secara langsung menggunakan indeks array tanpa membutuhkan pointer seperti pada Binary Search Tree.

Pada Array 1D dengan indeks mulai dari 0, posisi parent dapat dihitung menggunakan rumus `(i - 1) // 2`, child kiri menggunakan `2 * i + 1`, dan child kanan menggunakan `2 * i + 2`.

Penggunaan Array 1D juga lebih hemat memori karena tidak perlu menyimpan pointer untuk setiap node. Selain itu, akses elemen menjadi lebih sederhana dan proses insert maupun extract dapat dilakukan dengan kompleksitas waktu O(log N).

Jadi, penggunaan Array 1D lebih efisien dan praktis untuk Binary Heap karena strukturnya sudah teratur dan posisi setiap node dapat dihitung melalui indeks.

---

## B. Analisis 2

**Pertanyaan:**

Diberikan Max-Heap Array: `[90, 80, 70, 30, 10, 60, 50]`. Tuliskan perubahan isi Array langkah demi langkah saat dilakukan operasi `insert(95)` lalu dilanjutkan dengan `extract_max()`!

**Jawaban:**

Array awal yang diberikan adalah:

```python
[90, 80, 70, 30, 10, 60, 50]
```

### 1. Proses Insert(95)

Pertama, angka 95 dimasukkan ke posisi terakhir array sehingga menjadi:

```python
[90, 80, 70, 30, 10, 60, 50, 95]
```

Selanjutnya, angka 95 dibandingkan dengan parent-nya, yaitu 30. Karena 95 lebih besar, kedua angka tersebut ditukar sehingga array menjadi:

```python
[90, 80, 70, 95, 10, 60, 50, 30]
```

Kemudian, angka 95 dibandingkan dengan parent berikutnya, yaitu 80. Karena 95 lebih besar, keduanya ditukar menjadi:

```python
[90, 95, 70, 80, 10, 60, 50, 30]
```

Setelah itu, 95 dibandingkan lagi dengan 90. Karena 95 lebih besar, keduanya ditukar sehingga menghasilkan:

```python
[95, 90, 70, 80, 10, 60, 50, 30]
```

Dengan demikian, hasil setelah operasi `insert(95)` adalah:

```python
[95, 90, 70, 80, 10, 60, 50, 30]
```

### 2. Proses Extract_Max()

Selanjutnya dilakukan operasi `extract_max()` untuk mengambil elemen terbesar, yaitu 95 yang berada pada posisi root. Elemen terakhir, yaitu 30, dipindahkan ke posisi root setelah 95 dihapus. Array sementara menjadi:

```python
[30, 90, 70, 80, 10, 60, 50]
```

Kemudian, angka 30 dibandingkan dengan kedua child-nya, yaitu 90 dan 70. Karena 90 merupakan angka yang lebih besar, maka 30 ditukar dengan 90 sehingga array menjadi:

```python
[90, 30, 70, 80, 10, 60, 50]
```

Setelah itu, angka 30 dibandingkan lagi dengan child-nya, yaitu 80 dan 10. Karena 80 lebih besar, keduanya ditukar sehingga menghasilkan:

```python
[90, 80, 70, 30, 10, 60, 50]
```

Jadi, hasil akhir setelah operasi `extract_max()` adalah:

```python
[90, 80, 70, 30, 10, 60, 50]
```

Sedangkan nilai yang dikembalikan oleh operasi tersebut adalah `95`.

### Kesimpulan

Berdasarkan proses tersebut, operasi `insert(95)` dilakukan dengan menambahkan elemen baru dan membandingkannya dengan parent menggunakan proses *heapify up*. Sementara itu, operasi `extract_max()` dilakukan dengan mengambil elemen terbesar dari root, menggantinya dengan elemen terakhir, kemudian melakukan *heapify down*. Kedua proses tersebut bertujuan untuk menjaga aturan Max-Heap, yaitu setiap parent harus memiliki nilai lebih besar daripada child-nya.

---

## C. Analisis 3

**Pertanyaan:**

Mengapa kita menyertakan variabel `self._counter` di dalam tuple `(priority, self._counter, task_name)` saat memasukkan data ke dalam MinHeap? Apa yang terjadi jika dua tugas memiliki nilai prioritas yang sama tanpa adanya `self._counter`?

**Jawaban:**

Variabel `self._counter` digunakan untuk menentukan urutan tugas yang memiliki nilai prioritas sama agar tugas yang dimasukkan lebih awal dapat dieksekusi lebih dahulu. Dengan adanya `self._counter`, sistem dapat menerapkan prinsip FIFO (*First In, First Out*) ketika terdapat dua atau lebih tugas dengan prioritas yang sama.

Selain itu, `self._counter` membantu menjaga urutan perbandingan tuple di dalam MinHeap. Jika dua tugas memiliki prioritas yang sama, sistem akan membandingkan nilai counter sebelum membandingkan nama tugas. Dengan begitu, urutan eksekusi tetap stabil dan sesuai dengan urutan masuknya tugas.

Jika tidak menggunakan `self._counter`, MinHeap akan membandingkan elemen berikutnya dalam tuple, yaitu nama tugas. Akibatnya, urutan tugas dengan prioritas sama bisa ditentukan berdasarkan urutan alfabet nama tugas, bukan berdasarkan waktu masuknya. Hal ini dapat menyebabkan urutan eksekusi tidak sesuai dengan prinsip FIFO.

Jadi, penggunaan `self._counter` sangat penting untuk menjaga kestabilan antrean dan memastikan tugas dengan prioritas sama diproses sesuai urutan kedatangannya.

---

## D. Hasil Pengujian

Pengujian dilakukan menggunakan `unittest` untuk memastikan seluruh fungsi Heap, Heap Sort, dan Priority Queue berjalan dengan baik.

Perintah untuk menjalankan pengujian:

```bash
python -m unittest -v test_praktikum_12.py
```

Hasil pengujian:

```text
test_heap_sort_ascending ... ok
test_max_heap_operations ... ok
test_min_heap_operations ... ok
test_priority_queue_tie_breaker ... ok

----------------------------------------------------------------------
Ran 4 tests

OK
```

**Kesimpulan Pengujian:**

Berdasarkan hasil pengujian, seluruh 4 test berhasil dijalankan tanpa error. Hal ini menunjukkan bahwa implementasi MinHeap, MaxHeap, Heap Sort, dan TaskPriorityQueue telah berjalan sesuai dengan yang diharapkan.