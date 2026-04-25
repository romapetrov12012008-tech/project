from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from shop.models import Category, Product
from .serializers import CategorySerializer, ProductSerializer

@api_view(['GET'])
def api_root(request):
    return Response({
        'message': 'API магазина одежды',
        'endpoints': {
            'categories': '/api/categories/',
            'products': '/api/products/',
        }
    })

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'

class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.filter(available=True)
    serializer_class = ProductSerializer
    lookup_field = 'slug'