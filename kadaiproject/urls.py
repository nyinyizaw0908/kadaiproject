from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('account/', include('customer.urls', namespace='customer')),
    path('', include('jlptapp.urls', namespace='jlptapp')),
]
