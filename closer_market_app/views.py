from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, FormView, TemplateView,DetailView
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Product, Basket, Order
from .forms import RegisterForm, LoginForm


class ProductListView(LoginRequiredMixin, ListView):
    '''
    (Список товаров на главной странице) делаем проверку на вход/регистрацию пользователя 
    если нет то перекидываем на страницу choice
    '''
    model = Product
    login_url = '/choice/'
    template_name = 'home.html'
    context_object_name = 'products'

class ProductCartView(LoginRequiredMixin,DetailView):
    '''(Карточка одного товара) так-же делаем проверку'''
    model = Product
    login_url = '/choice/'
    template_name = 'product_cart.html'
    context_object_name = 'product'
    
class BasketListView(LoginRequiredMixin, ListView):
    '''Корзина так-же нужно быть залогининым чтобы ею пользоваться'''
    model = Basket
    login_url = '/choice/'
    template_name = 'basket.html'
    context_object_name = 'basket'

def add_to_cart(request, product_id):
    '''
    Тут мы получаем POST запрос из шаблона product_cart.html - Id самого продукта и его кол-во,
    а дальше добавляем в БД Корзины имя пользователя и его запрос и переносим пользователя на страницу Корзины
    '''
    product = Product.objects.get(id=product_id)
    quantity = request.POST.get('quantity')
    try:
        quantity = int(quantity)
    except (ValueError, TypeError):
        quantity = 1

    cart_item = Basket.objects.filter(
        buyer = request.user,
        product = product
    ).first()

    if cart_item:
        cart_item.quantity += quantity
        cart_item.save()
    else:
        Basket.objects.create(
            buyer = request.user,
            product = product,
            quantity = quantity,
        )

    return redirect('basket')

def delete_cart(request, item_id):
    cart_item = get_object_or_404(Basket, id=item_id, buyer=request.user)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()

    return redirect('basket')



class ConfirmView(TemplateView):
    model = User
    template_name = 'confirm.html'
    context_object_name = 'user'

class UsView(TemplateView):
    template_name = 'us.html'

class OrderView(TemplateView):
    model = Order
    template_name = 'order.html'


class RegisterView(FormView):
    '''
    Форма для регистрации на сайте
    сохраняем пользлователя в БД
    '''
    template_name = 'reg.html'
    form_class = RegisterForm
    success_url = '/'

    def form_valid(self, form):
        username = form.cleaned_data['username']
        email = form.cleaned_data['email']
        password = form.cleaned_data['password']

        if not username:
            form.add_error('name', 'Имя пользователя обязательно')
            return self.form_invalid(form)
        
        User.objects.create_user(
            username = username,
            email = email,
            password = password
        )
        return super().form_valid(form)
    

class LoginView(FormView):
    '''
    Форма для входа если аккаунт имеется
    проверяем существует ли пользователь в БД
    '''
    template_name = 'log.html'
    form_class = LoginForm
    success_url = '/'

    def form_valid(self, form):
        username = form.cleaned_data['name']
        password = form.cleaned_data['password']

        user = authenticate(self.request, username=username, password=password)
        
        if user is not None:
            login(self.request, user)
            messages.success(self.request, f'Добро пожаловать, {username}!')
            return redirect('home')
        else:
            messages.error(self.request, 'Неверное имя пользователя или пароль')
            return self.form_invalid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Пожалуйста, исправьте ошибки в форме')
        return super().form_invalid(form)
    

def logout_view(request):
    logout(request)
    return redirect('choice')

class ChoiceView(TemplateView):
    template_name = 'choice.html'