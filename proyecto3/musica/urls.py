from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from musica import views

router = DefaultRouter() 
router.register('vinilos',views.VinilosViewSet)

urlpatterns = [
    path('',views.index, name='index'),
    path('inicio/',views.inicio, name='inicio'),
    path('comprar/<int:id>',views.comprar, name='comprar'),
    path('ticket/<int:id>', views.ticket, name='ticket'),
    path('admin/', admin.site.urls),
    path('',include(router.urls)),
]