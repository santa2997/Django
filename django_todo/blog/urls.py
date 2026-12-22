from django.urls import path
from . import views

app_name = 'blog'
urlpatterns = [
    path('', views.BlogListView.as_view(), name='index'),
    path('detail/<int:pk>/',views.BlogDetailView.as_view(), name='detail'),
    path('create/', views.BlogCreateView.as_view(), name='create'),
    path('update/<int:pk>', views.BlogUpdateView.as_view(), name='update'),
    path('delete/<int:pk>', views.BlogDeleteView.as_view(), name='delete'),
]