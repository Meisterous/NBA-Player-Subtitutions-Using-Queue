class Queue:
    def __init__(self):
        self.data = []

    def enqueue(self, pemain):
        self.data.append(pemain)

    def dequeue(self):
        if len(self.data) == 0:
            return None
        return self.data.pop(0)

pemain_inti = ["Doncic", "Reaves", "James", "Hachimura", "Hayes"]

cadangan = Queue()
cadangan.enqueue("Smart")
cadangan.enqueue("Kennard")
cadangan.enqueue("Knecht")
cadangan.enqueue("Vanderbilt")
cadangan.enqueue("Koloko")
cadangan.enqueue("Kleber")
cadangan.enqueue("LaRavia")
cadangan.enqueue("James Jr")

print("Starting 5:", pemain_inti)
print("Substitutes:", cadangan.data)

keluar = "Doncic"
print(keluar, "keluar")

pemain_inti.remove(keluar)
cadangan.enqueue(keluar)

masuk = cadangan.dequeue()
print(masuk, "masuk")

pemain_inti.append(masuk)

print("Pemain inti sekarang:", pemain_inti)
print("Cadangan sekarang:", cadangan.data)