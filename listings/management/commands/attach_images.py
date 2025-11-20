import os
from django.core.management.base import BaseCommand
from django.conf import settings
from listings.models import Listing, ListingImage


class Command(BaseCommand):
    help = 'Attach all images from listings/static/listings/images to every Listing (replaces existing images)'

    def handle(self, *args, **options):
        images_dir = os.path.join(settings.BASE_DIR, 'listings', 'static', 'listings', 'images')
        if not os.path.isdir(images_dir):
            self.stdout.write(self.style.ERROR(f'Images directory not found: {images_dir}'))
            return

        # find files that are not placeholders/header created by the app
        allowed_ext = ('.jpg', '.jpeg', '.png', '.webp', '.svg')
        files = [f for f in os.listdir(images_dir)
                 if f.lower().endswith(allowed_ext) and not f.lower().startswith(('placeholder', 'header'))]

        if not files:
            self.stdout.write(self.style.WARNING('No user images found in images directory.'))
            self.stdout.write(self.style.NOTICE(f'Found these files (ignored): {os.listdir(images_dir)}'))
            return

        listings = Listing.objects.all()
        total = 0
        for listing in listings:
            # remove existing images for a clean replace
            listing.images.all().delete()
            for fname in files:
                url = f'/static/listings/images/{fname}'
                ListingImage.objects.create(listing=listing, url=url)
                total += 1

        self.stdout.write(self.style.SUCCESS(f'Attached {len(files)} images to {listings.count()} listings ({total} images total)'))
