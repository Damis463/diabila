from datetime import timezone
from xmlrpc.client import DateTime
from django.db import models
from django.shortcuts import render
from django.db import models
from django.utils import timezone  # ✅

from django.db import models

class Religion(models.Model):
    TYPE_CHOICES = [
        ('hajj', 'Hajj' ),
        ('omra', 'Omra'),
        ('preche', 'Prêche'),
        ('apprentissage', 'Apprentissage'),
    ]

    type_contenu = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        unique=False,  # un type = un seul enregistrement
    )
    titre = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='religion/%Y/%m/%d/', blank=True, null=True)
    video = models.FileField(upload_to='religion/%Y/%m/%d/', null=True, blank=True)
    vue = models.PositiveIntegerField(default=0)
    lecture = models.PositiveIntegerField(default=0) 
    likes = models.PositiveIntegerField(default=0) 
    date_publication = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_type_contenu_display()} - {self.titre}"



class Colonie(models.Model):
    ville = models.CharField(max_length=200)
    titre = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='colonie/', null=True, blank=True)
    video = models.FileField(upload_to='colonie/', null=True, blank=True)
    vue = models.PositiveIntegerField(default=0)
    lecture = models.PositiveIntegerField(default=0) 
    likes = models.PositiveIntegerField(default=0) 
    date_publication = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre


# voiture
class Voiture_location(models.Model):
    car_modele = models.CharField(max_length=100)
    car_description = models.TextField()
    image3 = models.ImageField(upload_to='voiture/', null=True, blank=True)
    image2 = models.ImageField(upload_to= 'voiture/', null=True, blank=True)
    image1 = models.ImageField(upload_to='voiture/', null=True, blank=True)
    numero = models.CharField(default='+223 79 17 14 56', max_length=50)
    disponible = models.BooleanField(default=True)
    date_publication = models.DateTimeField(auto_now_add=True)
    vues = models.PositiveIntegerField(default=0)
    likes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.car_modele


# Appartement
class Appartement(models.Model):
    quartier = models.CharField(max_length=100)
    appart_description = models.TextField()
    image1 = models.ImageField(upload_to='Appartement/', null=True, blank=True)
    image2 = models.ImageField(upload_to='Appartement/', null=True, blank=True)
    disponible = models.BooleanField(default=True)
    climatisation = models.BooleanField(default=False)
    vues = models.PositiveIntegerField(default=0)
    likes = models.PositiveIntegerField(default=0)
    date_publication = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.quartier




# Appartement
class Evenement(models.Model):
    titre = models.CharField(max_length=100)
    description = models.TextField()
    image1 = models.ImageField(upload_to='Appartement/', null=True, blank=True)
    image2 = models.ImageField(upload_to='Appartement/', null=True, blank=True)
    vues = models.PositiveIntegerField(default=0)
    likes = models.PositiveIntegerField(default=0)
    date_publication = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.titre





class Caroussel(models.Model):
    titre = models.CharField(max_length=100)
    image1 = models.ImageField(upload_to='caroussel/', null=True, blank=True)
    image2 = models.ImageField(upload_to='caroussel/', null=True, blank=True)
    image3 = models.ImageField(upload_to='caroussel/', null=True, blank=True)
    date_publication = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre











from django.db import models
from django.utils import timezone


class Reservation(models.Model):
    TYPE_VOYAGE_CHOICES = [
        ('hajj', 'Hajj'),
        ('omra', 'Omra'),
        ('colonie', 'Colonie de vacances'),
        ('personnel', 'Personnel'),
    ]

    TYPE_TRAJET_CHOICES = [
        ('aller_simple', 'Aller simple'),
        ('aller_retour', 'Aller-retour'),
    ]

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    contact = models.CharField(max_length=20)
    type_voyage = models.CharField(max_length=20, choices=TYPE_VOYAGE_CHOICES)
    type_trajet = models.CharField(max_length=20, choices=TYPE_TRAJET_CHOICES, default='aller_simple')
    pays_depart = models.CharField(max_length=100, help_text="Destination libre pour tous les pays")
    destination = models.CharField(max_length=100, help_text="Destination libre pour tous les pays")
    date_depart = models.DateField()
    date_retour = models.DateField(null=True, blank=True)  # Renseigner seulement si aller-retour
    date_reservation = models.DateTimeField(default=timezone.now, editable=False)

    def __str__(self):
        return f"{self.nom} {self.prenom} - {self.type_voyage} ({self.get_type_trajet_display()}) vers {self.destination}"




class SOS(models.Model):
    latitude = models.FloatField()
    longitude = models.FloatField()
    message = models.TextField(blank=True, null=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"SOS reçu le {self.date_creation}"





class Representant(models.Model):
    LOCATION_CHOICES = [
        ("MALI", "Mali"),
        ("INTERNATIONAL", "International"),
    ]

    full_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30)
    location = models.CharField(
        max_length=20,
        choices=LOCATION_CHOICES,
        default="MALI"
    ) 

    def __str__(self):
        return f"{self.full_name} ({self.get_location_display()})"
