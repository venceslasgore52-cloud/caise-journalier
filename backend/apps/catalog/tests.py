from django.test import TestCase

from apps.account.models import User
from .models import Category, Product


class CategoryModelTest(TestCase):
    def test_category_creation(self):
        category = Category.objects.create(
            name='Boissons',
            description='Boissons disponibles',
        )

        self.assertEqual(category.name, 'Boissons')
        self.assertEqual(str(category), 'Boissons')


class ProductModelTest(TestCase):
    def test_product_creation(self):
        user = User.objects.create_user(
            email='test@example.com',
            password='test-password',
            name='Test',
            last_name='User',
        )
        category = Category.objects.create(
            name='Boissons',
            description='Boissons disponibles',
        )
        product = Product.objects.create(
            user=user,
            name='Coca-Cola',
            description='Boisson gazeuse',
            price='1.99',
            category=category,
        )

        self.assertEqual(str(product), 'Coca-Cola')
        self.assertEqual(product.category, category)
