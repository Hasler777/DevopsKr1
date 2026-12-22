import unittest

from contact_checker import validate_email, validate_phone


class ContactCheckerTests(unittest.TestCase):
    def test_valid_email(self):
        self.assertTrue(validate_email("student+test@example.com"))

    def test_invalid_email(self):
        self.assertFalse(validate_email("student@example"))
        self.assertFalse(validate_email("student@@example.com"))
        self.assertFalse(validate_email(".student@example.com"))
        self.assertFalse(validate_email("student..name@example.com"))
        self.assertFalse(validate_email("student@-example.com"))
        self.assertFalse(validate_email("student@example-.com"))

    def test_valid_phone(self):
        self.assertTrue(validate_phone("+7 999 123-45-67"))
        self.assertTrue(validate_phone("79991234567"))

    def test_invalid_phone(self):
        self.assertFalse(validate_phone("89991234567"))
        self.assertFalse(validate_phone("+7999123"))
