import unittest

from core.tree import build_tree
from tests.test_rules import make_proc


class TestBuildTree(unittest.TestCase):
    def test_children_and_roots(self):
        a = make_proc(pid=1, ppid=0)
        b = make_proc(pid=2, ppid=1)
        c = make_proc(pid=3, ppid=1)
        orphan = make_proc(pid=4, ppid=999)

        roots, children = build_tree([a, b, c, orphan])

        self.assertEqual({r.pid for r in roots}, {1, 4})
        self.assertEqual({ch.pid for ch in children[1]}, {2, 3})

    def test_process_is_not_its_own_child(self):
        loop = make_proc(pid=5, ppid=5)
        roots, children = build_tree([loop])
        self.assertEqual(len(roots), 1)
        self.assertEqual(children, {})


if __name__ == "__main__":
    unittest.main()