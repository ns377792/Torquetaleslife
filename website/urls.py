from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('gallery/', views.gallery, name='gallery'),
<<<<<<< HEAD
=======
    path('menu/', views.menu, name='menu'),
    path('about-us/', views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('contact/', views.contact, name='contact'),
    path('reservation/thank-you/', views.reservation_thank_you, name='reservation_thank_you'),
>>>>>>> temp-branch
]
