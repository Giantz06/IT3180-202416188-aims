import unittest

from aims.cart import Cart
from aims.dvd import DigitalVideoDisc


class SortTest(unittest.TestCase):
    def setUp(self):
        self.cart = Cart()
        for title, cost in (("Star Wars", 24.95), ("aladdin", 18.99), ("The Lion King", 9.95)):
            self.cart.add_dvd(DigitalVideoDisc(title, cost=cost))

    def test_sort_by_title(self):
        self.cart.sort_by_title()
        self.assertEqual([d.title for d in self.cart.items], ["aladdin", "Star Wars", "The Lion King"])

    def test_sort_by_cost(self):
        self.cart.sort_by_cost()
        self.assertEqual([d.cost for d in self.cart.items], [9.95, 18.99, 24.95])


if __name__ == "__main__":
    unittest.main()
