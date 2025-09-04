
from rest_framework.routers import DefaultRouter
from django.urls import path, include
from api.views import ReligionViewSet, EvenementViewSet, Voiture_locationViewSet, AppartementViewSet, ColonieViewSet, CarousselViewSet, ReservationViewSet

router = DefaultRouter()
router.register(r'religion', ReligionViewSet)
router.register(r'evenement', EvenementViewSet)
router.register(r'appartement', AppartementViewSet)
router.register(r'voiture', Voiture_locationViewSet)
router.register(r'colonie', ColonieViewSet)
router.register(r'caroussel', CarousselViewSet)
router.register(r'reservation', ReservationViewSet, basename='reservation')


urlpatterns = [
    path('', include(router.urls)),
]
