from django.test import TestCase
from django.contrib.auth.models import User
from .models import Product, Basket

class ProductTest(TestCase):
    def test_product_creation(self):
        product = Product.objects.create(
            name ="Футболка",
            price =1200,
            description ="Футболка из хлопка M размер",
            quantity =5
        )
        self.assertEqual(product.name, "Футболка")
        self.assertEqual(product.price, 1200)

class BasketTest(TestCase):
    def test_add_to_basket(self): 
        user = User.objects.create_user(username="Jack", password="123")
        product = Product.objects.create(name="Джинсы", price=500)
        basket = Basket.objects.create(
            buyer=user,
            product=product,
            quantity=1
        )
        self.assertEqual(basket.product.name, "Джинсы")
        self.assertEqual(basket.quantity, 1)