from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BranchViewSet, CategoryViewSet, ProductViewSet, OrderViewSet , UserViewSet

router = DefaultRouter()
router.register(r'branches', BranchViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'products', ProductViewSet)
router.register(r'orders', OrderViewSet, basename='orders')
router.register(r'users', UserViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
