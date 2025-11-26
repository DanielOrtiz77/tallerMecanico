"""
URL configuration for tallerMecanico project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from tallerApp.views import (
    homeTaller,
    dashboard,
    login_usuario,
    logout_usuario,
    registrar_usuario,
    clientes_view,
    vehiculos_view,
    servicios_view,
    servicio_nuevo,
    servicio_detalle,
    agregar_repuesto,
    repuestos_view,
    tipos_servicio_view,
    estado_vehiculo_view,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard, name='home'),
    path('login/', login_usuario, name='login'),
    path('login-page/', homeTaller, name='login_page'),
    path('logout/', logout_usuario, name='logout'),
    path('registro/', registrar_usuario, name='registro'),
    path('clientes/', clientes_view, name='clientes'),
    path('vehiculos/', vehiculos_view, name='vehiculos'),
    path('servicios/', servicios_view, name='serviciosGTM'),
    path('servicio/nuevo/', servicio_nuevo, name='servicio_nuevo'),
    path('servicio/<int:servicio_id>/', servicio_detalle, name='servicio_detalle'),
    path('servicio/<int:servicio_id>/agregar-repuesto/', agregar_repuesto, name='agregar_repuesto'),
    path('repuestos/', repuestos_view, name='repuestos'),
    path('repuestos/editar/<int:repuesto_id>/', repuestos_view, name='editar_repuesto'),
    path('tipos-servicio/', tipos_servicio_view, name='tipos_servicio'),
    path('estado-vehiculo/', estado_vehiculo_view, name='estado_vehiculo'),
]

# Configuración para servir archivos media en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
