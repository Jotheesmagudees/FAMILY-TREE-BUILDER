from family_tree import FamilyTree


def build_example():
    ft = FamilyTree()
    ft.set_parent_child("John", "Mary")
    ft.set_parent_child("Anna", "Mary")
    ft.set_parent_child("Mary", "Sam")
    ft.set_parent_child("Mary", "Lily")
    print("Family tree:\n")
    print(ft.display())
    print("\nAncestors of Sam:", ft.get_ancestors("Sam"))
    print("Descendants of John:", ft.get_descendants("John"))


if __name__ == "__main__":
    build_example()
