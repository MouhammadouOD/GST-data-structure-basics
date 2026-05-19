# Systeme de gestion de contacts
# Utilise une liste doublement chainee + une table de hachage (dict)
# + une recherche de sous-chaine (algorithme naif)


class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name} - {self.phone}"


class Node:
    def __init__(self, contact):
        self.contact = contact
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, contact):
        new_node = Node(contact)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        return new_node

    def display_forward(self):
        current = self.head
        if current is None:
            print("Aucun contact a afficher.")
            return
        print("\n--- Contacts (ordre normal) ---")
        while current:
            print(current.contact)
            current = current.next

    def display_backward(self):
        current = self.tail
        if current is None:
            print("Aucun contact a afficher.")
            return
        print("\n--- Contacts (ordre inverse) ---")
        while current:
            print(current.contact)
            current = current.prev


def naive_substring_search(text, pattern):
    # Recherche naive de sous-chaine, insensible a la casse
    text = text.lower()
    pattern = pattern.lower()
    n = len(text)
    m = len(pattern)
    if m == 0:
        return True
    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == pattern[j]:
            j += 1
        if j == m:
            return True
    return False


class ContactManager:
    def __init__(self):
        self.contacts_list = DoublyLinkedList()
        self.contacts_hash = {}

    def add_contact(self, name, phone):
        if name in self.contacts_hash:
            print(f"Le contact '{name}' existe deja.")
            return
        contact = Contact(name, phone)
        self.contacts_list.append(contact)
        self.contacts_hash[name] = contact
        print("Contact ajoute.")

    def search_by_keyword(self, keyword):
        matches = []
        current = self.contacts_list.head
        while current:
            if naive_substring_search(current.contact.name, keyword):
                matches.append(current.contact)
            current = current.next
        if matches:
            for c in matches:
                print(f"Correspondance trouvee : {c}")
        else:
            print("Aucune correspondance.")

    def search_by_name(self, name):
        contact = self.contacts_hash.get(name)
        if contact:
            print(f"Trouve : {contact}")
        else:
            print(f"Aucun contact avec le nom '{name}'.")

    def display_forward(self):
        self.contacts_list.display_forward()

    def display_backward(self):
        self.contacts_list.display_backward()


def menu():
    manager = ContactManager()
    while True:
        print("\n1. Ajouter un contact")
        print("2. Rechercher par mot-cle")
        print("3. Rechercher par nom exact")
        print("4. Afficher tous (ordre normal)")
        print("5. Afficher tous (ordre inverse)")
        print("6. Quitter")

        choice = input("\nChoisir une option : ").strip()

        if choice == "1":
            name = input("Nom : ").strip()
            phone = input("Telephone : ").strip()
            if name and phone:
                manager.add_contact(name, phone)
            else:
                print("Nom et telephone obligatoires.")
        elif choice == "2":
            keyword = input("Mot-cle de recherche : ").strip()
            manager.search_by_keyword(keyword)
        elif choice == "3":
            name = input("Nom exact : ").strip()
            manager.search_by_name(name)
        elif choice == "4":
            manager.display_forward()
        elif choice == "5":
            manager.display_backward()
        elif choice == "6":
            print("Au revoir !")
            break
        else:
            print("Option invalide.")


if __name__ == "__main__":
    menu()
