from rest_framework import serializers
from index.models import (
    Religion,
    Colonie,
    Voiture_location,
    Appartement,
    Evenement,
    Caroussel,
    Reservation,
    SOS,
    Representant,
)


class ReligionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Religion
        fields = '__all__'


class ColonieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Colonie
        fields = '__all__'


class VoitureLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Voiture_location
        fields = '__all__'


class AppartementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appartement
        fields = '__all__'


class EvenementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evenement
        fields = '__all__'


class CarousselSerializer(serializers.ModelSerializer):
    class Meta:
        model = Caroussel
        fields = '__all__'


class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = '__all__'


class SOSSerializer(serializers.ModelSerializer):
    class Meta:
        model = SOS
        fields = '__all__'


class RepresentantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Representant
        fields = '__all__'
