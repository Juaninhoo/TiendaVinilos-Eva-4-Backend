from django.db import models
from django.conf import settings

# Create your models here.

class Vinilos(models.Model):
    tituloAlbum=models.CharField(max_length=50)
    artista=models.CharField(max_length=50)
    anno=models.PositiveIntegerField()
    color=models.CharField(max_length=20)
    precio=models.PositiveIntegerField()
    stock=models.PositiveIntegerField() 
    medidaPulgadas=models.PositiveIntegerField()
    velocidadRpm=models.PositiveIntegerField()
    imagen=models.ImageField(upload_to='vinilos')

    def __str__(self):
        return self.tituloAlbum + self.artista + '(' + str(self.anno) + ')'

class Clientes(models.Model):
    nombre=models.CharField(max_length=50)
    email=models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.nombre 

class Ventas(models.Model):
    vinilo=models.ForeignKey(Vinilos, on_delete=models.CASCADE)
    cliente=models.ForeignKey(Clientes, on_delete=models.CASCADE)
    codigo=models.CharField(max_length=50, blank=True)
    cantidad=models.PositiveIntegerField()
    total_original=models.PositiveIntegerField(default=0)
    total_descuento=models.PositiveIntegerField(default=0)
    total_final=models.PositiveIntegerField(default=0)
    fecha=models.DateField()