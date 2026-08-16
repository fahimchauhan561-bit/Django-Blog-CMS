from app.models import User, Customer
from .views import UserListCreateView, EditUserDetailView
from .views import CustomerListCreateView, EditCustomerDetail
from django.urls import path

urlpatterns = [
    path('user/', UserListCreateView.as_view()),
    path('user/<int:pk>', EditUserDetailView.as_view()),
    path('Customer/', CustomerListCreateView.as_view()),
    path('Customer/<int:pk>', EditCustomerDetail.as_view()),
]
