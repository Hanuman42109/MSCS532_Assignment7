# ----------------------------------------------
# Combined Hash Table: Separate Chaining + Open Addressing
# Interactive, Dynamic, User-Driven Program
# ----------------------------------------------

class SeparateChainingHashTable:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.table = [[] for _ in range(capacity)]

    def _hash(self, key):
        return hash(key) % self.capacity

    def insert(self, key, value):
        idx = self._hash(key)
        bucket = self.table[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)  # update
                print("Updated existing key.")
                return
        bucket.append((key, value))
        print("Inserted successfully.")

    def search(self, key):
        idx = self._hash(key)
        for k, v in self.table[idx]:
            if k == key:
                return v
        return None

    def delete(self, key):
        idx = self._hash(key)
        bucket = self.table[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                print("Deleted successfully.")
                return True
        print("Key not found.")
        return False

    def display(self):
        for i, bucket in enumerate(self.table):
            print(f"Index {i}: {bucket}")


class LinearProbingHashTable:
    _DELETED = object()

    def __init__(self, capacity=10):
        self.capacity = capacity
        self.keys = [None] * capacity
        self.values = [None] * capacity
        self.size = 0

    def _hash(self, key):
        return hash(key) % self.capacity

    def insert(self, key, value):
        idx = self._hash(key)
        start = idx

        while True:
            if self.keys[idx] is None or self.keys[idx] is self._DELETED:
                self.keys[idx] = key
                self.values[idx] = value
                print("Inserted successfully.")
                return
            if self.keys[idx] == key:
                self.values[idx] = value
                print("Updated existing key.")
                return
            idx = (idx + 1) % self.capacity
            if idx == start:
                print("Hash table full!")
                return

    def search(self, key):
        idx = self._hash(key)
        start = idx

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                return self.values[idx]
            idx = (idx + 1) % self.capacity
            if idx == start:
                break
        return None

    def delete(self, key):
        idx = self._hash(key)
        start = idx

        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                self.keys[idx] = self._DELETED
                self.values[idx] = None
                print("Deleted successfully.")
                return True
            idx = (idx + 1) % self.capacity
            if idx == start:
                break
        print("Key not found.")
        return False

    def display(self):
        for i in range(self.capacity):
            print(f"Index {i}: ({self.keys[i]}, {self.values[i]})")


# ---------------------------------------------------
# Interactive Menu System
# ---------------------------------------------------

def main():
    print("==== HASH TABLE PROGRAM ====")
    print("1. Separate Chaining")
    print("2. Open Addressing (Linear Probing)")

    choice = int(input("Choose a method: "))

    if choice == 1:
        ht = SeparateChainingHashTable()
        print("\nUsing Separate Chaining...\n")
    else:
        ht = LinearProbingHashTable()
        print("\nUsing Open Addressing (Linear Probing)...\n")

    while True:
        print("\n===== MENU =====")
        print("1. Insert Key-Value")
        print("2. Search Key")
        print("3. Delete Key")
        print("4. Display Hash Table")
        print("5. Exit")

        option = int(input("Enter your choice: "))

        if option == 1:
            key = input("Enter key: ")
            value = input("Enter value: ")
            ht.insert(key, value)

        elif option == 2:
            key = input("Enter key to search: ")
            result = ht.search(key)
            if result is not None:
                print(f"Value: {result}")
            else:
                print("Key not found.")

        elif option == 3:
            key = input("Enter key to delete: ")
            ht.delete(key)

        elif option == 4:
            ht.display()

        elif option == 5:
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")

# Run the program
if __name__ == "__main__":
    main()
