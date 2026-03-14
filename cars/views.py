from rest_framework.viewsets import ModelViewSet

from .models import Car
from .serializers import CarSerializer


class CarViewSet(ModelViewSet):
    queryset = Car.objects.all().order_by("id")
    serializer_class = CarSerializer

