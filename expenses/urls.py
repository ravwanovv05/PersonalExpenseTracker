from django.urls import path
from . import views

urlpatterns = [
    path('transactions/', views.transaction_list, name='transaction-list'),
    path('transactions/create/', views.transaction_create, name='transaction-create'),
    path('transactions/<int:pk>/', views.transaction_detail, name='transaction-detail'),
    path('transactions/<int:pk>/update', views.transaction_update, name='transaction-update'),
    path('transactions/<int:pk>/delete', views.transaction_delete, name='transaction-delete')
]