SIZE = 10
EMPTY = None
DELETED = "DELETED"


class HashTable:
    def __init__(self):
        self.table = [EMPTY] * SIZE

    # Division method
    def hash_function(self, key):
        return key % SIZE

    # Insert a key
    def insert(self, key):
        index = self.hash_function(key)
        first_deleted = -1

        for i in range(SIZE):
            pos = (index + i) % SIZE

            if self.table[pos] == key:
                print("Key already exists.")
                return

            if self.table[pos] == DELETED and first_deleted == -1:
                first_deleted = pos

            if self.table[pos] is EMPTY:
                if first_deleted != -1:
                    pos = first_deleted
                self.table[pos] = key
                print("Key inserted successfully.")
                return

        if first_deleted != -1:
            self.table[first_deleted] = key
            print("Key inserted successfully.")
        else:
            print("Hash table is full.")

    # Search for a key
    def search(self, key):
        index = self.hash_function(key)

        for i in range(SIZE):
            pos = (index + i) % SIZE

            if self.table[pos] is EMPTY:
                break

            if self.table[pos] == key:
                print("Key found at index", pos)
                return

        print("Key not found.")

    # Delete a key
    def delete(self, key):
        index = self.hash_function(key)

        for i in range(SIZE):
            pos = (index + i) % SIZE

            if self.table[pos] is EMPTY:
                break

            if self.table[pos] == key:
                self.table[pos] = DELETED
                print("Key deleted successfully.")
                return

        print("Key not found.")

    # Display the hash table
    def display(self):
        print("\nHash Table:")
        for i in range(SIZE):
            value = self.table[i]
            if value is EMPTY:
                print(i, ":", "EMPTY")
            elif value == DELETED:
                print(i, ":", "DELETED")
            else:
                print(i, ":", value)


# Main program
ht = HashTable()

while True:
    print("\n1. Insert")
    print("2. Search")
    print("3. Delete")
    print("4. Display")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        key = int(input("Enter key to insert: "))
        ht.insert(key)

    elif choice == "2":
        key = int(input("Enter key to search: "))
        ht.search(key)

    elif choice == "3":
        key = int(input("Enter key to delete: "))
        ht.delete(key)

    elif choice == "4":
        ht.display()

    elif choice == "5":
        print("Program terminated.")
        break

    else:
        print("Invalid choice.")

