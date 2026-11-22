"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.
    hash_table = {}
    hash_table["apple"] = 1
    hash_table["banana"] = 2
    hash_table["orange"] = 3
    hash_table["lemon"] = 4
    hash_table["lime"] = 5
    print(hash_table)
    # The Python dictionary behaves like a hash table because it is implemented as one.
    # The keys are hashed to produce the index of the value in the array.


    print("\n=== INSERT OPERATIONS ===")

    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    print("\n=== LOOKUP OPERATIONS ===")
    print("Lookup \"apple\":", hash_table["apple"])
    print("Lookup \"banana\":", hash_table["banana"])
    # The lookup works by hashing the key to an index that Python can map to the value.
    # Python also double checks the value to ensure it is in the correct index.

    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    print("\n=== UPDATE OPERATIONS ===")
    print("Before update:", hash_table)
    hash_table["apple"] = 10
    print("After update:", hash_table)
    # Updating a value causes Python to hash the key, finds an existing value,
    # and update the value reference to the new value. The old value is not removed
    # until its reference count reaches 0. When that happens, CPython frees the memory.

    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    print("\n=== DELETE OPERATIONS ===")
    print("Before deletion:", hash_table)
    del hash_table["apple"]
    print("After deletion:", hash_table)
    # Deleting a key-value pair starts with Python performing a lookup to find the key-value pair.
    # Once found, Python removes both the key and value references from the dictionary.
    # The memory is not freed until the reference count reaches 0.
    # A "tombstone" is left in the dictionary to indicate that lookups should probe past it.

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASES ===")
    print("Lookup a missing key")
    # hash_table["pineapple"] would raise a KeyError
    # Using hash_table.get("pineapple") would return None
    print("Lookup \"pineapple\":", hash_table.get("pineapple"))
    print("Delete a missing key")
    # del hash_table["pineapple"] would raise a KeyError
    # Using hash_table.pop("pineapple", None) would return None
    print("Delete \"pineapple\":", hash_table.pop("pineapple", None))
    
    print("\n=== REAL WORLD SCENARIO ===")
    # A simple real world scenario would be a phone book.
    # The phone book is a collection of names and phone numbers
    # The names are the keys and the phone numbers are the values.
    phone_book = {
        "John Doe": "123-456-7890",
        "Jane Smith": "098-765-4321",
        "Alice Johnson": "111-222-3333",
        "Bob Brown": "444-555-6666",
        "Charlie Davis": "777-888-9999"
    }
    print("Phone book:", phone_book)
    # The phone book is a good example of a hash table because it is a collection of key-value pairs.


if __name__ == "__main__":
    main()