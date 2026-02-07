from django.contrib import admin

# Register your models here.
from .models import Profile, MessagePublie, Follow

# Enregistrement simple
admin.site.register(Profile)
admin.site.register(Follow)

# Enregistrement personnalisé pour voir les colonnes dans la liste
@admin.register(MessagePublie)
class MessagePublieAdmin(admin.ModelAdmin):
    list_display = ('poster', 'date_creation', 'contenu_court')
    list_filter = ('date_creation', 'poster')

    def contenu_court(self, obj):
        return obj.contenu[:50]
    contenu_court.short_description = 'Extrait du message'

