from django.core.management.base import BaseCommand
from store.models import Product


class Command(BaseCommand):
    help = 'Load sample products into the database'

    def handle(self, *args, **options):
        sample_products = [
            {
                'name': 'Vintage Camera',
                'slug': 'vintage-camera',
                'description': 'A retro-style film camera for collectors and enthusiasts.',
                'price': '79.99',
                'image_url': 'https://images.unsplash.com/photo-1519183071298-a2962be90b4b?auto=format&fit=crop&w=800&q=80',
                'stock': 12,
            },
            {
                'name': 'Wireless Headphones',
                'slug': 'wireless-headphones',
                'description': 'Comfortable over-ear Bluetooth headphones with noise isolation.',
                'price': '129.99',
                'image_url': 'https://images.unsplash.com/photo-1518444029136-3f0f6c0d3d2f?auto=format&fit=crop&w=800&q=80',
                'stock': 30,
            },
            {
                'name': 'Coffee Mug',
                'slug': 'coffee-mug',
                'description': 'Ceramic mug, 350ml capacity, dishwasher safe.',
                'price': '9.50',
                'image_url': 'https://images.unsplash.com/photo-1509042239860-f550ce710b93?auto=format&fit=crop&w=800&q=80',
                'stock': 100,
            },
            {
                'name': 'Notebook',
                'slug': 'notebook',
                'description': 'Hardcover A5 notebook with 200 pages.',
                'price': '14.00',
                'image_url': 'https://images.unsplash.com/photo-1515879218367-8466d910aaa4?auto=format&fit=crop&w=800&q=80',
                'stock': 50,
            },
        ]

        created = 0
        updated = 0
        for p in sample_products:
            obj, was_created = Product.objects.get_or_create(slug=p['slug'], defaults={
                'name': p['name'],
                'description': p['description'],
                'price': p['price'],
                'stock': p['stock'],
                'image_url': p.get('image_url', ''),
            })
            if was_created:
                created += 1
                self.stdout.write(self.style.SUCCESS(f'Created product: {obj.name}'))
            else:
                # update fields to match sample data
                obj.name = p['name']
                obj.description = p['description']
                obj.price = p['price']
                obj.stock = p['stock']
                obj.image_url = p.get('image_url', '')
                obj.save()
                updated += 1
                self.stdout.write(self.style.NOTICE(f'Updated product: {obj.name}'))

        self.stdout.write(self.style.SUCCESS(f'Done. Created: {created}, Updated: {updated}'))
