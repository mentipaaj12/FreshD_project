from django.urls import path
from . import views

urlpatterns = [
    path('home/<str:name>', views.home),
    path('about/', views.about),
    path('contact/', views.contact),
    path('menu/', views.menu),
    path('user/<str:name>/', views.user),
    path('product/<int:id>/', views.product),
    path('orders/<int:order_id>/<str:executive>/', views.orders),
    path('product12/', views.product12),
    path('test/<int:marks>/', views.testing),
    path('students/', views.students),
    path('toppers/', views.toppers)
]