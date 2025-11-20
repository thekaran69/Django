from django.core.management.base import BaseCommand
from listings.models import Listing
import random


class Command(BaseCommand):
    help = 'Seed the database with sample listings'

    def handle(self, *args, **options):
        cities = ['Mumbai', 'Delhi', 'Bengaluru', 'Chennai', 'Hyderabad', 'Pune']
        Listing.objects.all().delete()
        # create listings with categories and images
        for i in range(1, 31):
            lt = random.choice([Listing.SALE, Listing.RENT])
            category = random.choice([Listing.APARTMENT, Listing.VILLA, Listing.PLOT, Listing.OFFICE])
            l = Listing.objects.create(
                title=f'Property #{i} - {category.title()}',
                description=f'A lovely {category} property number {i} with all amenities included. Ideal for families and investors.',
                price=random.randrange(300000, 50000000),
                listing_type=lt,
                city=random.choice(cities),
                address=f'{i} Example Street, Some Locality',
                bedrooms=None if category == Listing.PLOT else random.choice([1,2,3,4]),
                bathrooms=None if category == Listing.PLOT else random.choice([1,2,3]),
                area_sqft=random.randrange(300, 10000) if category != Listing.PLOT else random.randrange(200, 10000),
                category=category,
            )
            # Add 3 different placeholder images per listing from available 15 images
            for n in range(1, 4):
                # Distribute images: each listing gets 3 different images from the 15 available
                img_index = ((i * 3 + n - 4) % 15) + 1
                url = f"/static/listings/images/placeholder{img_index}.avif"
                l.images.create(url=url)

        self.stdout.write(self.style.SUCCESS('Seeded 30 listings with images'))
