from django.urls import path
from . import views

app_name = 'listings'

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search, name='search'),
    path('listing/<int:pk>/', views.listing_detail, name='listing_detail'),
    path('buy/', views.by_type, {'listing_type': 'sale'}, name='buy'),
    path('rent/', views.by_type, {'listing_type': 'rent'}, name='rent'),
    path('plots/', views.by_category, {'category': 'plot'}, name='plots'),
]
