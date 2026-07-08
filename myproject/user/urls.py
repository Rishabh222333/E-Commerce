from django.urls import path
from .import views
urlpatterns=[
    path('',views.index),
    path('home/',views.index),
    path('aboutus/',views.about),
    path('team/',views.team),
    path('gallery/',views.gallery),
    path('category/',views.category),
    path('services/',views.services),
    path('cart/',views.cart),
    path('contact/',views.contact),
    path('details/',views.details),
    path('login/',views.login),
    path('orders/',views.orders),
    path('product/',views.product),
    path('profile/',views.profile),
    path('registration/',views.registration),
    path('dashboard/',views.dashboard),
    path('logout/',views.logout),

   
  
]