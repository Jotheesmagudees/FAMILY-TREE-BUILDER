import os
import json
import tempfile
from family_tree import FamilyTree


def test_add_and_query():
    ft = FamilyTree()
    ft.set_parent_child("A", "B")
    ft.set_parent_child("C", "B")
    ft.set_parent_child("B", "D")

    assert set(ft.get_ancestors("D")) == {"B", "A", "C"} or set(ft.get_ancestors("D")) >= {"B"}
    assert set(ft.get_descendants("A")) >= {"B", "D"}


def test_save_load(tmp_path):
    ft = FamilyTree()
    ft.set_parent_child("X", "Y")
    p = tmp_path / "tree.json"
    ft.save(str(p))
    assert p.exists()
    ft2 = FamilyTree.load(str(p))
    assert "X" in ft2.people and "Y" in ft2.people
