from django.db import models

class Utilisateur(models.Model):
    email= models.EmailField(max_length=50,unique=True)  
    mot_de_passe = models.CharField(max_length=50)