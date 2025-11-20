# Hash Table Implementation (Separate Chaining + Open Addressing)

This project contains a combined interactive Python program that demonstrates two major collision-resolution strategies used in hash tables:

1. **Separate Chaining**
2. **Open Addressing (Linear Probing)**

The program is *fully interactive* and allows users to:
- Choose the hashing method at runtime  
- Insert key–value pairs  
- Search for keys  
- Delete entries  
- Display the full hash table  
- Exit at any time  

---

## 🚀 Features

### ✔ Two Hash Table Implementations
- **Separate Chaining:** Uses lists to handle collisions at each index  
- **Open Addressing (Linear Probing):** Uses probing to find the next available slot  

### ✔ Interactive and Dynamic
Once the program runs, the user is prompted with a menu to choose operations.

### ✔ Easy to Extend
The code is modular and can be expanded to include:
- Quadratic probing  
- Double hashing  
- Dynamic resizing  
- Load factor monitoring  

---

## ▶️ How to Run the Program

1. Ensure you have **Python 3** installed.
2. Save the `main.py` file in a folder along with this README.
3. Open a terminal or command prompt in that folder.
4. Run:

```bash
python3 main.py
```

---

## 📘 How the Program Works

When you start the program, you will be prompted to choose:

```
1. Separate Chaining
2. Open Addressing (Linear Probing)
```

After choosing an implementation, you will see a menu:

```
===== MENU =====
1. Insert Key-Value
2. Search Key
3. Delete Key
4. Display Hash Table
5. Exit
```

You can perform operations until you choose to exit.

---

## 🧪 Example Session (Sample Output)

```
==== HASH TABLE PROGRAM ====
1. Separate Chaining
2. Open Addressing (Linear Probing)
Choose a method: 1

Using Separate Chaining...

===== MENU =====
1. Insert Key-Value
2. Search Key
3. Delete Key
4. Display Hash Table
5. Exit
Enter your choice: 1
Enter key: apple
Enter value: 10
Inserted successfully.
```

---

## 📄 Code Overview

The code defines two classes:

### **SeparateChainingHashTable**
- Stores buckets as lists
- Handles collisions by appending entries

### **LinearProbingHashTable**
- Stores keys and values in parallel lists
- Uses probing when collisions occur

Both classes implement:
- `insert()`
- `search()`
- `delete()`
- `display()`

---

## 📝 Notes

- This program does not include automatic resizing but can be enhanced to support it.
- The hashing uses Python's built-in `hash()` function.

---