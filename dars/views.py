from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Test
from .serializer import TestSerislizer

class TestApiView(ListCreateAPIView):
    queryset = Test.objects.all()
    serializer_class = TestSerislizer

class TestDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Test.objects.all()
    serializer_class = TestSerislizer   