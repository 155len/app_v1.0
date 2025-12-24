from django.urls import path
from .views import (
    MemoListView, MemoCreateView, MemoUpdateView, 
    MemoDeleteView, MemoCompleteView, SubscribeReminderView, 
    CategoryListView
)

urlpatterns = [
    path('', MemoListView.as_view(), name='memo_list'),
    path('create/', MemoCreateView.as_view(), name='memo_create'),
    path('<int:pk>/', MemoUpdateView.as_view(), name='memo_update'),
    path('<int:pk>/delete/', MemoDeleteView.as_view(), name='memo_delete'),
    path('<int:pk>/complete/', MemoCompleteView.as_view(), name='memo_complete'),
    path('subscribe/', SubscribeReminderView.as_view(), name='subscribe_reminder'),
    path('categories/', CategoryListView.as_view(), name='memo_categories'),
]
