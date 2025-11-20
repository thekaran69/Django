from django.db import models


class Listing(models.Model):
    SALE = 'sale'
    RENT = 'rent'
    LISTING_TYPE_CHOICES = [
        (SALE, 'Sale'),
        (RENT, 'Rent'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    listing_type = models.CharField(max_length=10, choices=LISTING_TYPE_CHOICES, default=SALE)
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=255, blank=True)
    bedrooms = models.PositiveSmallIntegerField(null=True, blank=True)
    bathrooms = models.PositiveSmallIntegerField(null=True, blank=True)
    area_sqft = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # Category helps group listings by property type
    APARTMENT = 'apartment'
    VILLA = 'villa'
    PLOT = 'plot'
    OFFICE = 'office'
    CATEGORY_CHOICES = [
        (APARTMENT, 'Apartment'),
        (VILLA, 'Villa'),
        (PLOT, 'Plot / Land'),
        (OFFICE, 'Office / Commercial'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default=APARTMENT)

    def __str__(self):
        return f"{self.title} - {self.city} - ₹{self.price}"


class ListingImage(models.Model):
    listing = models.ForeignKey(Listing, related_name='images', on_delete=models.CASCADE)
    url = models.URLField()

    def __str__(self):
        return f"Image for {self.listing_id} -> {self.url}"

    
def _unsplash_for_listing(listing_id, w=800, h=520, idx=None, query='house'):
    # Use Unsplash Source to fetch a themed image. The `sig` parameter provides a pseudo-random
    # but stable image per seed value. We include listing id and optional index to vary images.
    if idx is None:
        sig = f"{listing_id}"
    else:
        sig = f"{listing_id}-{idx}"
    # Example: https://source.unsplash.com/1200x800/?house&sig=123
    return f"https://source.unsplash.com/{w}x{h}/?{query}&sig={sig}"


def _first_image_url_for(listing):
    img = listing.images.first()
    if img and img.url:
        return img.url
    # Fallback to local static placeholder (served by Django staticfiles)
    return f"/static/listings/images/placeholder1.avif"


def _image_urls_for(listing):
    imgs = list(listing.images.all())
    if imgs:
        return [i.url for i in imgs]
    # fallback to three local static placeholders
    # use the single AVIF placeholder for all fallback slots
    return [f"/static/listings/images/placeholder1.avif" for _ in (1, 2, 3)]


# Attach convenience properties to Listing via monkey-patching to avoid circular imports
Listing.first_image_url = property(lambda self: _first_image_url_for(self))
Listing.image_urls = property(lambda self: _image_urls_for(self))
