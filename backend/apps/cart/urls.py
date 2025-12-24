from django.urls import path
from .views import CartListView, CartAddView, CartUpdateView, CartDeleteView, CartClearView

urlpatterns = [
    path('', CartListView.as_view(), name='cart_list'),
    path('add/', CartAddView.as_view(), name='cart_add'),
    path('<int:pk>/', CartUpdateView.as_view(), name='cart_update'),
    path('<int:pk>/delete/', CartDeleteView.as_view(), name='cart_delete'),
    path('clear/', CartClearView.as_view(), name='cart_clear'),
]
