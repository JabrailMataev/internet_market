from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProductListView.as_view(), name='home'),
    path('choice/', views.ChoiceView.as_view(), name='choice'),
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('confirm/', views.ConfirmView.as_view(), name='confirm'),
    path('logout/', views.logout_view, name='logout'),

    path('us/', views.UsView.as_view(), name='us'),

    path('product_cart/<int:pk>/', views.ProductCartView.as_view(), name='cart'),

    path('basket/', views.BasketListView.as_view(), name='basket'),
    path('add_cart/<int:product_id>/', views.add_to_cart, name='add'),
    path('delete_cart/<int:item_id>/', views.delete_cart, name='delete'),


    path('order/',views.OrderView.as_view(), name='order')
]