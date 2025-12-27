import unittest
from app import (
    documents,
    directories,
    check_document_existence,
    get_document_owner,
    get_all_owners,
    get_document_shelf,
    delete_document,
    move_document,
    add_document,
    add_shelf
)


class TestSecretaryApp(unittest.TestCase):

    def setUp(self):
        # Сбрасываем состояние перед каждым тестом
        global documents, directories
        documents[:] = [
            {"type": "passport", "number": "2207 876234", "name": "Василий Гупкин"},
            {"type": "invoice", "number": "11-2", "name": "Геннадий Покемонов"},
            {"type": "insurance", "number": "10006", "name": "Аристарх Павлов"}
        ]
        directories.clear()
        directories.update({
            '1': ['2207 876234', '11-2', '5455 028765'],
            '2': ['10006'],
            '3': []
        })

    def test_check_document_existence(self):
        self.assertTrue(check_document_existence("11-2"))
        self.assertFalse(check_document_existence("999"))

    def test_get_document_owner(self):
        self.assertEqual(get_document_owner("10006"), "Аристарх Павлов")
        self.assertIsNone(get_document_owner("999"))

    def test_get_all_owners(self):
        owners = get_all_owners()
        self.assertEqual(owners, {"Василий Гупкин", "Геннадий Покемонов", "Аристарх Павлов"})

    def test_get_document_shelf(self):
        self.assertEqual(get_document_shelf("11-2"), "1")
        self.assertIsNone(get_document_shelf("999"))

    def test_delete_document_success(self):
        doc_num, deleted = delete_document("11-2")
        self.assertTrue(deleted)
        self.assertEqual(doc_num, "11-2")
        self.assertNotIn("11-2", [d["number"] for d in documents])
        self.assertNotIn("11-2", directories["1"])

    def test_delete_document_not_found(self):
        doc_num, deleted = delete_document("999")
        self.assertFalse(deleted)

    def test_move_document_to_existing_shelf(self):
        move_document("11-2", "2")
        self.assertNotIn("11-2", directories["1"])
        self.assertIn("11-2", directories["2"])

    def test_move_document_to_new_shelf(self):
        move_document("11-2", "99")
        self.assertIn("99", directories)
        self.assertIn("11-2", directories["99"])

    def test_add_document(self):
        shelf = add_document("777", "license", "Иван Иванов", "3")
        self.assertEqual(shelf, "3")
        self.assertIn({"type": "license", "number": "777", "name": "Иван Иванов"}, documents)
        self.assertIn("777", directories["3"])

    def test_add_document_to_new_shelf(self):
        add_document("888", "permit", "Петр Петров", "5")
        self.assertIn("5", directories)
        self.assertIn("888", directories["5"])

    def test_add_shelf(self):
        shelf, added = add_shelf("4")
        self.assertTrue(added)
        self.assertIn("4", directories)
        self.assertEqual(directories["4"], [])

    def test_add_existing_shelf(self):
        shelf, added = add_shelf("1")
        self.assertFalse(added)


if __name__ == '__main__':
    unittest.main()

