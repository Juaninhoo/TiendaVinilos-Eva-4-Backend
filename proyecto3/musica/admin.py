from django.contrib import admin
from musica.models import Vinilos, Clientes, Ventas

class VinilosForm(admin.ModelAdmin):
    list_display = ['tituloAlbum', 'artista', 'anno', 'precio', 'stock']

class ClientesForm(admin.ModelAdmin):
    list_display = ['nombre', 'email']

class VentasForm(admin.ModelAdmin):
    list_display = ['vinilo', 'cliente', 'cantidad', 'total_final']

admin.site.register(Vinilos, VinilosForm)
admin.site.register(Clientes, ClientesForm)
admin.site.register(Ventas, VentasForm)