from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import NotAuthenticated
from django.contrib.auth.models import User
from .models import Branch, Category, Product, Order
from .serializers import BranchSerializer, CategorySerializer, ProductSerializer, OrderSerializer, UserSerializer

# ---------------- Branch ----------------
class BranchViewSet(viewsets.ModelViewSet):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer

# ---------------- Category ----------------
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

# ---------------- Product ----------------
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

# ---------------- User ----------------
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    #permission_classes = [IsAuthenticated]  # только авторизованные могут смотреть пользователей

# ---------------- Order ----------------
class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    #permission_classes = [IsAuthenticated]  # только авторизованные пользователи

    def get_queryset(self):
        if self.request.user.is_anonymous:
            raise NotAuthenticated("Вы должны быть авторизованы, чтобы просматривать заказы")
        # пользователь видит только свои заказы
        return Order.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # при создании заказа автоматически присваиваем текущего пользователя
        if self.request.user.is_anonymous:
            raise NotAuthenticated("Вы должны быть авторизованы, чтобы создать заказ")
        serializer.save(user=self.request.user)




# Create your views here.
