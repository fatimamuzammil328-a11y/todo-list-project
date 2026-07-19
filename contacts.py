contacts = {}

def add_contact(name, phone):
    """Add a contact to the dictionary."""
    contacts[name] = phone
    return contacts[name]

def find_contact(name):
    """Return phone number for a given name, or None."""
    return contacts.get(name)

def delete_contact(name):
    """Remove a contact if it exists."""
    if name in contacts:
        del contacts[name]
        return True
    return False

def list_contacts():
    """Return all contacts sorted by name."""
    return dict(sorted(contacts.items()))

if __name__ == "__main__":
    add_contact("Ali", "0300-1234567")
    add_contact("Sara", "0311-9876543")

    assert find_contact("Ali") == "0300-1234567", "add/find failed"
    assert find_contact("Unknown") is None, "find should return None for missing contact"
    assert delete_contact("Sara") is True, "delete should return True for existing contact"
    assert delete_contact("Sara") is False, "delete should return False once already removed"
    assert list_contacts() == {"Ali": "0300-1234567"}, "list_contacts failed"

    print("All checks passed ✅")
    print("Current contacts:", list_contacts())
