from django.urls import path
from .views import create_booking,Get_BankAccount

urlpatterns=[
    path('create/',create_booking,name='create'),
    path('get_accounts/',Get_BankAccount,name='accounts')

]