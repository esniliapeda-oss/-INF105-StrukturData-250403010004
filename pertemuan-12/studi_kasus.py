
from praktikum_12 import MinHeap


class TriagePriorityQueue:
    """Antrean pasien triage menggunakan MinHeap."""

    def __init__(self):
        self._heap = MinHeap()
        self._counter = 0

    def is_empty(self):
        return self._heap.is_empty()

    def insert_patient(self, priority, patient_name):
        # Counter menjaga urutan kedatangan jika level prioritas sama.
        self._heap.insert((priority, self._counter, patient_name))
        self._counter += 1

    def peek_next_patient(self):
        """Melihat pasien berikutnya tanpa menghapusnya."""
        if self.is_empty():
            return None

        priority, _, patient_name = self._heap.peek()
        return priority, patient_name

    def get_next_patient(self):
        """Mengambil dan menghapus pasien dengan prioritas tertinggi."""
        if self.is_empty():
            return None

        priority, _, patient_name = self._heap.extract_min()
        return priority, patient_name


def main():
    queue = TriagePriorityQueue()

    pasien = [
        (3, "Andi - Demam Tinggi"),
        (5, "Budi - Flu Ringan"),
        (1, "Citra - Serangan Jantung"),
        (2, "Deni - Patah Tulang"),
        (4, "Eka - Luka Ringan"),
        (1, "Fajar - Sesak Napas Berat")
    ]

    print("=== MEMASUKKAN PASIEN ===")

    for priority, nama in pasien:
        queue.insert_patient(priority, nama)
        print(f"Pasien masuk: {nama}, Level {priority}")

    print("\n=== PASIEN PRIORITAS TERTINGGI (PEEK) ===")

    berikutnya = queue.peek_next_patient()

    if berikutnya:
        print(f"Level {berikutnya[0]} - {berikutnya[1]}")

    print("\n=== URUTAN PELAYANAN PASIEN ===")

    nomor = 1

    while not queue.is_empty():
        pasien_dilayani = queue.get_next_patient()

        print(
            f"{nomor}. Level {pasien_dilayani[0]} - "
            f"{pasien_dilayani[1]}"
        )

        nomor += 1


if __name__ == "__main__":
    main()
