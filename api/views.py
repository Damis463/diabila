from django.shortcuts import render

# Create your views here.

from rest_framework.decorators import action
from rest_framework.permissions import IsAdminUser

from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.response import  Response
from django.core.mail import send_mail
 

from rest_framework import viewsets,status
from index.models import  Religion, Evenement,Representant, SOS, Colonie, Appartement, Voiture_location, Caroussel, Reservation

from .serializers import ReligionSerializer,SOSSerializer, RepresentantSerializer, ReservationSerializer, ColonieSerializer, EvenementSerializer, AppartementSerializer, VoitureLocationSerializer, CarousselSerializer



class ReligionViewSet(viewsets.ModelViewSet):
    queryset = Religion.objects.all().order_by('-date_publication')
    serializer_class = ReligionSerializer

    # Optionnel : endpoint pour incrémenter les vues
    @action(detail=True, methods=['post'])
    def increment_vue(self, request, pk=None):
        religion = self.get_object()
        religion.vue += 1
        religion.save()
        return Response({'vue': religion.vue} )

    # Optionnel : endpoint pour incrémenter les likes
    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        religion = self.get_object()
        religion.likes += 1
        religion.save()
        return Response({'likes': religion.likes})

    # Optionnel : endpoint pour incrémenter les lectures
    @action(detail=True, methods=['post'])
    def increment_lecture(self, request, pk=None):
        religion = self.get_object()
        religion.lecture += 1
        religion.save()
        return Response({'lecture': religion.lecture})





class EvenementViewSet(viewsets.ModelViewSet):
    queryset = Evenement.objects.all().order_by('-date_publication')
    serializer_class = EvenementSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.vue += 1
        instance.save()
        serializer = self.get_serializer(instance)
        return Response({'vue': evenement.vue}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        evenement = self.get_object()
        evenement.likes += 1
        evenement.save()
        return Response({'status': 'like ajouté', 'likes': evenement.likes})







class Voiture_locationViewSet(viewsets.ModelViewSet):
    queryset = Voiture_location.objects.all().order_by('-date_publication')
    serializer_class = VoitureLocationSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.vue += 1
        instance.save()
        serializer = self.get_serializer(instance)
        return Response({'vue': Voiture_location.vue}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        voiture_location = self.get_object()
        voiture_location.likes += 1
        voiture_location.save()
        return Response({'status': 'like ajouté', 'likes': voiture_location.likes})












class ColonieViewSet(viewsets.ModelViewSet):
    queryset = Colonie.objects.all().order_by('-date_publication')
    serializer_class = ColonieSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.vue += 1
        instance.save()
        serializer = self.get_serializer(instance)
        return Response({'vue': instance.vue}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        colonie = self.get_object()
        colonie.likes += 1
        colonie.save()
        return Response({'status': 'like ajouté', 'likes': colonie.likes})






class AppartementViewSet(viewsets.ModelViewSet):
    queryset = Appartement.objects.all().order_by('-date_publication')
    serializer_class = AppartementSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.vue += 1
        instance.save()
        serializer = self.get_serializer(instance)
        return Response({'vue': instance.vue}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        appartement = self.get_object()
        appartement.likes += 1
        appartement.save()
        return Response({'status': 'like ajouté', 'likes': appartement.likes})








class CarousselViewSet(viewsets.ModelViewSet):
    queryset = Caroussel.objects.all().order_by('-date_publication')
    serializer_class = CarousselSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.vue += 1
        instance.save()
        serializer = self.get_serializer(instance)
        return Response({'vue': instance.vue}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        caroussel = self.get_object()
        caroussel.likes += 1
        caroussel.save()
        return Response({'status': 'like ajouté', 'likes': caroussel.likes})






class ReservationViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAdminUser]





class SOSViewSet(viewsets.ModelViewSet):
    queryset = SOS.objects.all().order_by('-date_creation')
    serializer_class = SOSSerializer

    @action(detail=False, methods=['post'])
    def envoyer(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        sos = serializer.save()

        # Ici tu peux notifier l’admin par email si tu veux
        
        send_mail(
            "🚨 Alerte SOS",
            f"SOS reçu : ({sos.latitude}, {sos.longitude})",
            "no-reply@tonapp.com",
            ["admin@tonapp.com"],
            fail_silently=True,
        )

        return Response({"message": "✅ SOS envoyé avec succès", "data": serializer.data})




class RepresentantViewSet(viewsets.ModelViewSet):
    queryset = Representant.objects.all()
    serializer_class = RepresentantSerializer