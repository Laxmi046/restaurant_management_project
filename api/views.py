from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Menu
from .serializers import MenuSerializer
from .permissions import IsManagerOrAdmin

class MenuViewSet(viewsets.ModelViewSet):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsAuthenticated, IsManagerOrAdmin]

# Create your views here.
