from dataclasses import dataclass, field
from typing import Dict, Set, List, Optional
import json


@dataclass
class Person:
    name: str
    gender: Optional[str] = None
    parents: Set[str] = field(default_factory=set)
    children: Set[str] = field(default_factory=set)

    def to_dict(self):
        return {
            "name": self.name,
            "gender": self.gender,
            "parents": list(self.parents),
            "children": list(self.children),
        }

    @staticmethod
    def from_dict(d):
        p = Person(d["name"], d.get("gender"))
        p.parents = set(d.get("parents", []))
        p.children = set(d.get("children", []))
        return p


class FamilyTree:
    def __init__(self):
        self.people: Dict[str, Person] = {}

    def add_person(self, name: str, gender: Optional[str] = None) -> Person:
        if name in self.people:
            p = self.people[name]
            if gender is not None:
                p.gender = p.gender or gender
            return p
        p = Person(name, gender)
        self.people[name] = p
        return p

    def set_parent_child(self, parent_name: str, child_name: str):
        parent = self.add_person(parent_name)
        child = self.add_person(child_name)
        parent.children.add(child_name)
        child.parents.add(parent_name)

    def find(self, name: str) -> Optional[Person]:
        return self.people.get(name)

    def get_ancestors(self, name: str, generations: Optional[int] = None) -> List[str]:
        result: List[str] = []
        visited = set()

        def dfs(current: str, gen: int):
            if generations is not None and gen > generations:
                return
            person = self.people.get(current)
            if not person:
                return
            for p in person.parents:
                if p in visited:
                    continue
                visited.add(p)
                result.append(p)
                dfs(p, gen + 1)

        dfs(name, 1)
        return result

    def get_descendants(self, name: str, generations: Optional[int] = None) -> List[str]:
        result: List[str] = []
        visited = set()

        def dfs(current: str, gen: int):
            if generations is not None and gen > generations:
                return
            person = self.people.get(current)
            if not person:
                return
            for c in person.children:
                if c in visited:
                    continue
                visited.add(c)
                result.append(c)
                dfs(c, gen + 1)

        dfs(name, 1)
        return result

    def roots(self) -> List[str]:
        # People with no parents
        return [name for name, p in self.people.items() if not p.parents]

    def to_dict(self) -> Dict[str, Dict]:
        return {name: p.to_dict() for name, p in self.people.items()}

    def save(self, path: str):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, indent=2, ensure_ascii=False)

    @staticmethod
    def load(path: str) -> "FamilyTree":
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        ft = FamilyTree()
        for name, pd in data.items():
            ft.people[name] = Person.from_dict(pd)
        return ft

    def display(self) -> str:
        # Textual display starting from roots
        lines: List[str] = []

        def recurse(name: str, level: int, visited: Set[str]):
            lines.append("  " * level + name)
            if name in visited:
                return
            visited.add(name)
            for c in sorted(self.people.get(name, Person(name)).children):
                recurse(c, level + 1, visited)

        roots = sorted(self.roots())
        if not roots:
            # fallback: use all people
            roots = sorted(self.people.keys())
        visited: Set[str] = set()
        for r in roots:
            recurse(r, 0, visited)
        return "\n".join(lines)


if __name__ == "__main__":
    # simple demo
    ft = FamilyTree()
    ft.set_parent_child("Alice", "Bob")
    ft.set_parent_child("Charles", "Bob")
    ft.set_parent_child("Bob", "Daisy")
    print(ft.display())
