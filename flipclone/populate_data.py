# import os
# import django

# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
# django.setup()

# from products.models import Category, Product
# from django.contrib.auth import get_user_model

# User = get_user_model()

# # Create sample categories
# categories_data = [
#     {'name': 'Electronics', 'slug': 'electronics'},
#     {'name': 'Fashion', 'slug': 'fashion'},
#     {'name': 'Home & Kitchen', 'slug': 'home-kitchen'},
#     {'name': 'Books', 'slug': 'books'},
#     {'name': 'Sports', 'slug': 'sports'},
#     {'name': 'Beauty', 'slug': 'beauty'},
# ]

# for cat_data in categories_data:
#     Category.objects.get_or_create(**cat_data)

# print("Sample data populated successfully!")


import os
import django

# 🔹 Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from products.models import Category, Product


def populate_categories():
    categories = [
        {
            "name": "Mobiles",
            "image": "https://i.pinimg.com/736x/29/02/6c/29026c4e985d17fd3d572ab6a0aef7b9.jpg"
        },
        {
            "name": "Laptops",
            "image": "https://i.pinimg.com/1200x/2f/52/1c/2f521c7c802d4f9ec8a73e8fc8a18633.jpg"
        },
        {
            "name": "Fashion",
            "image": "https://i.pinimg.com/736x/0f/92/18/0f9218b68f1f1e7bba214ff08425d2a2.jpg"
        },
        {
            "name": "Electronics",
            "image": "https://i.pinimg.com/1200x/98/fd/5a/98fd5aaec71222f0931b067dc89bb1cc.jpg"
        },
        {
            "name": "Home Appliances",
            "image": "https://i.pinimg.com/736x/29/02/6c/29026c4e985d17fd3d572ab6a0aef7b9.jpg"
        },
    ]

    for cat in categories:
        category, created = Category.objects.update_or_create(
            name=cat["name"],
            defaults={"image": cat["image"]}
        )

        if created:
            print(f"✅ Category created: {category.name}")
        else:
            print(f"⚠️ Category already exists: {category.name}")


def populate_products():
    mobiles = Category.objects.get(name="Mobiles")
    laptops = Category.objects.get(name="Laptops")
    electronics = Category.objects.get(name="Electronics")
    fashion = Category.objects.get(name="Fashion")
    home_appliances = Category.objects.get(name="Home Appliances")

    products = [
        #mobiles
        {
            "category": mobiles,
            "name": "iPhone 17 Pro Max",
            "price": 79999,
            "description": "Apple iPhone 17 Pro Max with A16 Bionic chip",
            "image": "products/iphone_17pro.jpg"
        },
        {
            "category": mobiles,
            "name": "Samsung Galaxy S23",
            "price": 69999,
            "description": "Samsung flagship smartphone",
            "image": "products/s23.jpg",
        },
        {
            "category": mobiles,
            "name": "vivo T3 Pro 5G",
            "price": 11999,
            "description": "vivo T3 Pro 5G 128GB 8GB RAM Gsm Unlocked Phone Qualcomm SM7550-AB Snapdragon 7 Gen 3 50MP",
            "image": "products/vivo_t3.jpg",
            
        },
        {
            "category": mobiles,
            "name": "Nothing Phone 3a Pro 5G",
            "price": 34999,
            "description": "Nothing Phone (3a) Pro 5G (Grey, 12GB RAM + 256GB Storage)",
            "image": "products/nothing3a.jpg",
        },
        
        #laptops
        {
            "category": laptops,
            "name": "MacBook Air M2",
            "price": 114999,
            "description": "Apple MacBook Air with M2 chip",
            "image": "products/macbook.jpg",
        },
        {
            "category": laptops,
            "name": "Dell XPS 13",
            "price": 99999,
            "description": "Premium ultrabook from Dell",
            "image": "products/dellxps.jpg",
        },
        
        #electronics
        {
            "category": electronics,
            "name": "Mi Smart TV",
            "price": 29999,
            "description": "Smart TV with 4K resolution",
            "image": "products/smarttv.jpg",
        },
        {
            "category": electronics,
            "name": "Smartwatch",
            "price": 4999,
            "description": "Smartwatch with fitness tracking features",
            "image": "products/smartwatch.jpg",
        },
        
        #fashion
        {
            "category": fashion,
            "name": "Casual Shirt",
            "price": 999,
            "description": "Comfortable casual shirt",
            "image": "products/whiteshirt.jpg",
        },
        {
            "category": fashion,
            "name": "Formal Dress",
            "price": 1999,
            "description": "Stylish formal dress",
            "image": "products/formaldress.jpg",
        },
        
        #home appliances
        {
            "category": home_appliances,
            "name": "Vacuum Cleaner",
            "price": 2999,
            "description": "Powerful vacuum cleaner",
            "image": "products/vacuum.jpg",
        },
        {
            "category": home_appliances,
            "name": "Sofa",
            "price": 5999,
            "description": "Comfortable sofa set",
            "image": "products/soffa.jpg",
        },
        
        #more products
        {
            "category": electronics,
            "name": "Headphones",
            "price": 1999,
            "description": "Wireless headphones with noise cancellation",
            "image": "products/headphone.jpg"
        },
        {
            "category": fashion,
            "name": "Jeans",
            "price": 1499,
            "description": "Stylish denim jeans",
            "image": "products/jeans1.jpg"
        },
        {
            "category": home_appliances,
            "name": "Dishwasher",
            "price": 3999,
            "description": "Efficient dishwasher",
            "image": "products/dishwasher1.jpg"
        },
        {
            "category": electronics,
            "name": "Camera",
            "price": 4999,
            "description": "High-resolution camera with advanced features",
            "image": "products/camera.jpg"
        },
        {
            "category": fashion,
            "name": "Sneakers",
            "price": 1299,
            "description": "Comfortable and stylish sneakers",
            "image": "products/sneakers.jpg"
        },
        
        
    ]

    for prod in products:
        product, created = Product.objects.update_or_create(
            name=prod["name"],
            defaults={
                "category": prod["category"],
                "price": prod["price"],
                "description": prod["description"],
                "available": True,
                "image": prod.get("image", ""),
            }
        )

        if created:
            print(f"✅ Product created: {product.name}")
        else:
            print(f"⚠️ Product already exists: {product.name}")


if __name__ == "__main__":
    print("🚀 Populating database...")
    populate_categories()
    populate_products()
    print("🎉 Done!")
