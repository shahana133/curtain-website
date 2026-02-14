from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('', views.home, name='home'),
    path('gallery/', views.gallery, name='gallery'),
    path('contact/', views.contact, name='contact'),
    
    path('category/<int:category_id>/', views.category_products, name='category_products'),

    path('roman-blinds/', views.roman, name='roman'),
    path('zebra-blinds/', views.zebra, name='zebra'),
    path('triple-curtains/', views.triple, name='triple'),
    path('blackout-cloths/', views.blackout, name='blackout'),
    path('venetian-blinds/', views.venetian, name='venetian'),
    path('roller-blinds/', views.roller, name='roller'),
    path('pvc-cloth-blinds/', views.pvc, name='pvc'),
    path('vertical-blinds/', views.vertical, name='vertical'),
    path('designer-curtains/', views.designer, name='designer'),

    path('product/<int:id>/', views.product_detail, name='product_detail'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
