import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_category


class SearchByCategoryTest(unittest.TestCase):
    def test_search_by_category(self):
        lion = DigitalVideoDisc("The Lion King", "Animation")
        wars = DigitalVideoDisc("Star Wars", "Science Fiction")
        self.assertEqual(search_by_category([lion, wars], "animation"), [lion])


if __name__ == "__main__":
    unittest.main()
