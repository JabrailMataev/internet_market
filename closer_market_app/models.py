from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    '''Модель для товаров имя цена кол-во описание'''
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    description = models.TextField(blank=True, default='')
    quantity = models.PositiveIntegerField(default=1)
    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
    def __str__(self):
        return self.name
    
class Basket(models.Model):
    '''Модель для хранения интересующих товаров пользователя'''
    buyer = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    class Meta:
        verbose_name = 'Корзина'
    def __str__(self):
        return f'{self.buyer.username} - {self.product.name} {self.quantity}'

class Order(models.Model):
    '''Модель для оплаты с статутсами хранит данные - имя, адрес, дату, и цену товара'''
    STATUS_CHOICES = [
        ('new','новый'),
        ('paid','оплачен'),
        ('shipped','отправлен'),
        ('delivered','доставлен'),
        ('cancelled','отменен'),
    ]

    buyer = models.ForeignKey(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)
    total_price = models.IntegerField(default=0)

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']
    def __str__(self):
        return f'Заказ №{self.id} - {self.buyer.username} ({self.get_status_display()})'
    

class OrderItem(models.Model):
    '''Модель для копирования данных уже купленого товара хранит в себе цену на тот момент сам продукт и кол-во'''
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    product_name = models.CharField(max_length=100)
    price = models.IntegerField()
    quantity = models.PositiveIntegerField()
    class Meta:
        verbose_name = 'Товар в заказе'
        verbose_name_plural = 'Товары в заказе'
    def __str__(self):
        return f'{self.product_name} x{self.quantity} = {self.price * self.quantity} ₽'