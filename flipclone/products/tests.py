from django.test import TestCase, Client
from django.urls import reverse
from .models import Product, Category, Review
from users.models import User
from decimal import Decimal

class ProductDetailViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(name='Electronics', slug='electronics')
        self.product = Product.objects.create(
            category=self.category,
            name='Test Phone',
            slug='test-phone',
            price=Decimal('999.99'),
            description='A great phone',
            stock=10,
            available=True
        )
        self.user = User.objects.create_user(username='testuser', password='password')
        self.review = Review.objects.create(
            product=self.product,
            user=self.user,
            rating=5,
            comment='Great product!'
        )

    def test_product_detail_view_success(self):
        url = reverse('products:product_detail', args=[self.product.id, self.product.slug])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'products/product_detail.html')
        
        # Check context
        self.assertEqual(response.context['product'], self.product)
        self.assertIn('form', str(response.context['cart_product_form'])) # Form usually doesn't have a specific repr in context dict check, but key exists
        self.assertTrue(len(response.context['reviews']) == 1)
        self.assertEqual(response.context['reviews'][0], self.review)
        self.assertEqual(response.context['average_rating'], 5.0)
        
        # Check content
        self.assertContains(response, 'Test Phone')
        self.assertContains(response, 'Great product!')