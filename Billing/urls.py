from django.urls import path
from .views import Billing

urlpatterns = [

    # Billing Page
    path('', Billing, name='billing'),

]