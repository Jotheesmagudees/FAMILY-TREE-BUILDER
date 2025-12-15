import argparse
from family_tree import FamilyTree


def main():
    parser = argparse.ArgumentParser(description="Family Tree Builder CLI")
    sub = parser.add_subparsers(dest="cmd")

    p_add = sub.add_parser("add", help="Add a person")
    p_add.add_argument("name")
    p_add.add_argument("--gender", choices=["M", "F", "O"], help="Gender")

    p_parent = sub.add_parser("parent", help="Link parent -> child")
    p_parent.add_argument("parent")
    p_parent.add_argument("child")

    p_show = sub.add_parser("show", help="Show the tree")

    p_anc = sub.add_parser("ancestors", help="List ancestors")
    p_anc.add_argument("name")
    p_anc.add_argument("--gen", type=int, default=None)

    p_desc = sub.add_parser("descendants", help="List descendants")
    p_desc.add_argument("name")
    p_desc.add_argument("--gen", type=int, default=None)

    p_save = sub.add_parser("save", help="Save tree to file")
    p_save.add_argument("path")

    p_load = sub.add_parser("load", help="Load tree from file")
    p_load.add_argument("path")

    p_list = sub.add_parser("list", help="List people in tree")

    args = parser.parse_args()
    state = {}

    # simple session file
    session_path = ".family_tree_session.json"
    ft = FamilyTree()
    try:
        ft = FamilyTree.load(session_path)
    except Exception:
        pass

    if args.cmd == "add":
        ft.add_person(args.name, args.gender)
        print(f"Added {args.name}")
    elif args.cmd == "parent":
        ft.set_parent_child(args.parent, args.child)
        print(f"Linked parent {args.parent} -> {args.child}")
    elif args.cmd == "show":
        print(ft.display())
    elif args.cmd == "ancestors":
        print("\n".join(ft.get_ancestors(args.name, args.gen)))
    elif args.cmd == "descendants":
        print("\n".join(ft.get_descendants(args.name, args.gen)))
    elif args.cmd == "save":
        ft.save(args.path)
        print(f"Saved to {args.path}")
    elif args.cmd == "load":
        ft = FamilyTree.load(args.path)
        ft.save(session_path)
        print(f"Loaded from {args.path}")
    elif args.cmd == "list":
        for n in sorted(ft.people.keys()):
            print(n)
    else:
        parser.print_help()

    # persist session
    try:
        ft.save(session_path)
    except Exception:
        pass


if __name__ == "__main__":
    main()
