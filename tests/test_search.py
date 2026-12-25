import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_title


class SearchByTitleTest(unittest.TestCase):
    def test_search_ignores_case(self):
        lion = DigitalVideoDisc("The Lion King")
        self.assertEqual(search_by_title([lion, DigitalVideoDisc("Star Wars")], "lion"), [lion])


if __name__ == "__main__":
    unittest.main()
