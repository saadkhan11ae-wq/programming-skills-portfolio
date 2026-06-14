names = ["Jake", "Zoe", "Ian", "Ron", "Sam", "Dave"]
search_term = input("Enter the name you want to search for: ")

if search_term in names:
    print(f"Found! '{search_term}' is in the list.")
else:
    print(f"'{search_term}' was not found in the list.")