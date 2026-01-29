from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError

from .models import Order, CartItem
from .serializers import OrderSerializer, CartItemSerializer


class CartViewSet(viewsets.ModelViewSet):
    serializer_class = CartItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CartItem.objects.filter(
            user=self.request.user,
            order__isnull=True
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        user = self.request.user

        cart_items = CartItem.objects.filter(
            user=user,
            order__isnull=True
        )

        if not cart_items.exists():
            raise ValidationError("Cart is empty")

        total = 0
        for item in cart_items:
            total += item.product.price * item.quantity

        order = serializer.save(
            user=user,
            total_amount=total
        )

        cart_items.update(order=order)