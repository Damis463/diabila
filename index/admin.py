
from django.contrib import admin
from django.contrib.admin import AdminSite
from .models import Religion, Evenement, Appartement, Representant, Voiture_location, Caroussel, Reservation

# Register your models here.
admin.site.register(Religion)
admin.site.register(Evenement)
admin.site.register(Appartement)
admin.site.register(Voiture_location)
admin.site.register(Caroussel)
admin.site.register(Representant)
@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = (
        'nom', 'prenom', 'contact', 'type_voyage',
        'pays_depart', 'destination', 'date_depart',
        'date_retour', 'date_reservation'
    )
    search_fields = ('nom', 'prenom', 'destination')

