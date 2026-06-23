from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('home.urls')),

    path('Billing/', include('Billing.urls')),
    path('receive/', include('receive.urls')),
]