import unittest
from unittest.mock import patch

from env_check import (
    in_virtualenv,
    version_tuple,
    get_python_version,
    check_version
)


class TestEnvCheck(unittest.TestCase):

    def test_virtualenv_active(self):
        self.assertTrue(
            in_virtualenv("/project/.venv", "/usr")
        )

    def test_virtualenv_inactive(self):
        self.assertFalse(
            in_virtualenv("/usr", "/usr")
        )

    def test_version_tuple(self):
        self.assertEqual(
            version_tuple("3.8.10"),
            (3, 8, 10)
        )

    @patch("env_check.get_python_version", return_value="3.12.0")
    def test_check_version_passed(self, mock_version):
        self.assertTrue(check_version("3.8.10"))

    @patch("env_check.get_python_version", return_value="3.7.9")
    def test_check_version_failed(self, mock_version):
        self.assertFalse(check_version("3.8.10"))


if __name__ == "__main__":
    unittest.main()