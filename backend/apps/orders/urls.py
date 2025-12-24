from django.urls import path
from .views import OrderCreateView, OrderListView, OrderDetailView, OrderCompleteView

urlpatterns = [
    path('create/', OrderCreateView.as_view(), name='order_create'),
    path('', OrderListView.as_view(), name='order_list'),
    path('<int:pk>/', OrderDetailView.as_view(), name='order_detail'),
    path('<int:pk>/complete/', OrderCompleteView.as_view(), name='order_complete'),
]
