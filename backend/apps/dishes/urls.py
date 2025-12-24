from django.urls import path
from .views import DishListView, DishUploadView, DishUpdateView, DishDeleteView, CategoryListView

urlpatterns = [
    path('', DishListView.as_view(), name='dish_list'),
    path('upload/', DishUploadView.as_view(), name='dish_upload'),
    path('<int:pk>/', DishUpdateView.as_view(), name='dish_update'),
    path('<int:pk>/delete/', DishDeleteView.as_view(), name='dish_delete'),
    path('categories/', CategoryListView.as_view(), name='categories'),
]
