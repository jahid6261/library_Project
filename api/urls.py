
from django.urls import path, include
from rest_framework_nested import routers

from library.views import AuthorViewSet, CategoryViewSet, BookViewSet
from library.views import ReviewViewSet


from members.views import (
    MemberViewSet, CartViewSet, CartItemViewSet,
    OrderViewSet, OrderItemViewSet, BorrowRecordViewSet
)


router = routers.DefaultRouter()

router.register(r'authors', AuthorViewSet, basename='author')
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'books', BookViewSet, basename='book')


router.register(r'members', MemberViewSet, basename='member')
router.register(r'carts', CartViewSet, basename='cart')

router.register(r'orders', OrderViewSet, basename='order')
router.register(r'order-items', OrderItemViewSet, basename='orderitem')
router.register(r'borrow-records', BorrowRecordViewSet, basename='borrowrecord')


books_router = routers.NestedDefaultRouter(router, r'books', lookup='book')
books_router.register(r'reviews', ReviewViewSet, basename='book-reviews')

cart_router = routers.NestedDefaultRouter(router,'carts',lookup='cart')
cart_router.register('items',CartItemViewSet,basename='cart-item')


urlpatterns = [
    path('', include(router.urls)),        
    path('', include(books_router.urls)), 
     path('',include(cart_router.urls))
]