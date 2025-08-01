
class Person:
    def __init__(self, name):
        self.name = name
        self.parents = []
        self.children = []
    
    def add_parent(self, parent):
        if parent not in self.parents:
            self.parents.append(parent)
    
    def add_child(self, child):
        if child not in self.children:
            self.children.append(child)
            child.add_parent(self)  # Automatically add self as the child's parent

    def get_siblings(self):
        # Get siblings by checking shared parents
        siblings = []
        for parent in self.parents:
            siblings.extend(parent.children)
        
        siblings = list(set(siblings))  # Remove duplicates
        
        # Ensure 'self' is in the list before removing
        if self in siblings:
            siblings.remove(self)  # Remove self from the list if it exists
        
        return siblings

    def get_parents(self):
        # Return the list of parents
        return self.parents


# Create a dictionary to hold all the family members
family_members = {}

def get_person(name):
    if name not in family_members:
        family_members[name] = Person(name)
    return family_members[name]

# Function to handle user queries
def find_relation():
    print("Options: ")
    print("1. Find Siblings")
    print("2. Find Parents")
    print("3. Check if someone is a Grandparent")
    print("4. Exit")
    
    choice = input("Enter your choice (1/2/3/4): ")

    if choice == "1":
        # Find Siblings
        name = input("Enter the name of the person to find siblings: ")
        person = get_person(name)
        siblings = person.get_siblings()
        
        if siblings:
            print(f"{name}'s Siblings: ", [sibling.name for sibling in siblings])
        else:
            print(f"{name} has no siblings or doesn't exist in the family.")
        
    elif choice == "2":
        # Find Parents
        name = input("Enter the name of the person to find parents: ")
        person = get_person(name)
        parents = person.get_parents()
        
        if parents:
            print(f"{name}'s Parents: ", [parent.name for parent in parents])
        else:
            print(f"{name} has no parents or doesn't exist in the family.")
    
    elif choice == "3":
        # Check if someone is a Grandparent
        grandparent_name = input("Enter the name of the potential Grandparent: ")
        grandchild_name = input("Enter the name of the potential Grandchild: ")
        
        grandparent = get_person(grandparent_name)
        grandchild = get_person(grandchild_name)
        
        # Check if grandparent is actually a grandparent
        def is_grandparent(grandparent, grandchild):
            for child in grandparent.children:
                if grandchild in child.children:
                    return True
            return False
        
        if is_grandparent(grandparent, grandchild):
            print(f"{grandparent_name} is {grandchild_name}'s Grandparent.")
        else:
            print(f"{grandparent_name} is not {grandchild_name}'s Grandparent.")
    
    elif choice == "4":
        print("Exiting the program.")
        return False
    else:
        print("Invalid choice, please try again.")
    
    return True


# Main program loop
def main():
    # Adding family relationships (for example, user could define this)
    ram = get_person("Ram")
    hari = get_person("Hari")
    shyam = get_person("Shyam")
    ramesh = get_person("Ramesh")  # Example of a child for Ram

    # Set up the relationships (Change to suit your family structure)
    ram.add_child(hari)   # Ram is the father of Hari
    ram.add_child(shyam)  # Ram is the father of Shyam
    hari.add_child(ramesh)  # Hari is the father of Ramesh

    # Ask user for relations
    while find_relation():
        continue

if __name__ == "__main__":
    main()