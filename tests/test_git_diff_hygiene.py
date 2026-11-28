import unittest

from git_diff_hygiene import audit


class DiffHygieneTests(unittest.TestCase):
    def test_clean_patch(self):
        self.assertEqual(audit("diff --git a/a b/a\n@@ -1 +1 @@\n-old\n+new\n"), [])

    def test_added_trailing_space(self):
        result = audit("@@ -0,0 +1 @@\n+new \n")
        self.assertTrue(any("trailing whitespace" in issue for issue in result))

    def test_removed_trailing_space_is_not_new_defect(self):
        self.assertEqual(audit("@@ -1 +0,0 @@\n-old \n"), [])

    def test_conflict_marker(self):
        result = audit("@@ -1 +1 @@\n+<<<<<<< local\n")
        self.assertTrue(any("conflict marker" in issue for issue in result))

    def test_missing_hunk(self):
        self.assertTrue(any("no unified diff hunk" in issue for issue in audit("diff --git a/a b/a\n")))


if __name__ == "__main__":
    unittest.main()
