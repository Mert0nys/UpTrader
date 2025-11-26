from django.urls import path
from django.contrib import admin
from menu.views import home, about, menu_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('menu/', menu_view, name='menu')
]