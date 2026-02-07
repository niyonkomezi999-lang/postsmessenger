# from django.db import models
# from django.contrib.auth.models import User

# class Profile(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
    
#     def __str__(self):
#         return f"Profil de {self.user.username}"

# class MessagePublie(models.Model) :
#     contenu = models.TextField()
#     date_creation = models.DateTimeField(auto_now_add=True)
#     poster = models.ForeignKey(User, on_delete=models.CASCADE)

#     class Meta:
#         ordering = ['-date_creation']
    
#     def __str__(self):
#         date_publ = self.date_creation.strftime("%d/%m/%Y")
#         debut_message = self.contenu[:30]
#         return f"[{date_publ}] {self.poster.username} : {debut_message}..."

# class Follow(models.Model) :
#     id = models.BigAutoField(primary_key=True)
#     gagnant = models.ForeignKey(User, related_name="suiveurs", on_delete=models.CASCADE)
#     abonne = models.ForeignKey(User, related_name="abonnements", on_delete=models.CASCADE)
#     date_abonnement = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         # Empêche de s'abonner deux fois à la même personne
#         unique_together = ('gagnant', 'abonne') 

#     def __str__(self):
#         return f"{self.abonne.username} suit {self.gagnant.username}"

from django.db import models
from django.conf import settings # Plus robuste que l'import direct de User

class Profile(models.Model):
    # L'id BigAutoField est optionnel (Django le fait par défaut)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"Profil de {self.user.username}"

class MessagePublie(models.Model):
    contenu = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    poster = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        ordering = ['-date_creation']
    
    def __str__(self):
        # Sécurité si la date est absente
        date_str = self.date_creation.strftime("%d/%m/%Y") if self.date_creation else "Date inconnue"
        debut_msg = self.contenu[:30] if self.contenu else ""
        return f"[{date_str}] {self.poster.username} : {debut_msg}..."

class Follow(models.Model):
    gagnant = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="suiveurs", on_delete=models.CASCADE)
    abonne = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="abonnements", on_delete=models.CASCADE)
    date_abonnement = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('gagnant', 'abonne') 

    def __str__(self):
        return f"{self.abonne.username} suit {self.gagnant.username}"
