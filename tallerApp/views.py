from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from tallerApp.models import (
    Cliente, Vehiculo, Servicio, ServicioRepuesto,
    Repuesto, TipoServicio, EstadoVehiculo
)
from tallerApp.forms import (
    ClienteForm, VehiculoForm, ServicioForm,
    RepuestoForm, TipoServicioForm, EstadoVehiculoForm,
    ServicioRepuestoForm
)

# Página de inicio (login/registro)
def homeTaller(request):
    # Si el usuario ya está autenticado, redirigir al dashboard
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'tallerApp/index.html')

# Panel principal post-login
@login_required
def dashboard(request):
    # Obtener estadísticas para el dashboard
    total_clientes = Cliente.objects.count()
    total_vehiculos = Vehiculo.objects.count()
    total_servicios = Servicio.objects.count()
    total_repuestos = Repuesto.objects.count()
    
    return render(request, 'tallerApp/dashboard.html', {
        'total_clientes': total_clientes,
        'total_vehiculos': total_vehiculos,
        'total_servicios': total_servicios,
        'total_repuestos': total_repuestos,
    })

# Login de usuario
def login_usuario(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'tallerApp/index.html', {
                'error_login': 'Credenciales incorrectas'
            })
    return render(request, 'tallerApp/index.html')

# Registro de usuario
def registrar_usuario(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if User.objects.filter(username=username).exists():
            return render(request, 'tallerApp/index.html', {
                'error_registro': 'El usuario ya existe'
            })
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('home')
    return redirect('login')

# Logout
def logout_usuario(request):
    logout(request)
    return redirect('login')

# Clientes
@login_required
def clientes_view(request):
    clientes = Cliente.objects.all()
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('clientes')
    else:
        form = ClienteForm()
    return render(request, 'tallerApp/clientes.html', {
        'form': form,
        'clientes': clientes
    })

# Vehículos
@login_required
def vehiculos_view(request):
    vehiculos = Vehiculo.objects.select_related('cliente', 'estado').all()
    if request.method == 'POST':
        form = VehiculoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('vehiculos')
    else:
        form = VehiculoForm()
    return render(request, 'tallerApp/vehiculos.html', {
        'form': form,
        'vehiculos': vehiculos
    })

# Servicios
@login_required
def servicios_view(request):
    servicios = Servicio.objects.select_related('vehiculo', 'tipo_servicio').all()
    return render(request, 'tallerApp/servicios.html', {
        'servicios': servicios
    })

# Registrar nuevo servicio
@login_required
def servicio_nuevo(request):
    if request.method == 'POST':
        form = ServicioForm(request.POST)
        if form.is_valid():
            servicio = form.save()
            return redirect('servicio_detalle', servicio.id)
    else:
        form = ServicioForm()
    return render(request, 'tallerApp/servicios_nuevos.html', {'form': form})

# Detalle de servicio
@login_required
def servicio_detalle(request, servicio_id):
    servicio = get_object_or_404(Servicio.objects.select_related('vehiculo', 'tipo_servicio'), id=servicio_id)
    repuestos = ServicioRepuesto.objects.select_related('repuesto').filter(servicio=servicio)
    total_repuestos = sum(r.cantidad * r.precio_unitario for r in repuestos)
    precio_final = servicio.precio + total_repuestos
    return render(request, 'tallerApp/servicio_detalle.html', {
        'servicio': servicio,
        'repuestos': repuestos,
        'total_repuestos': total_repuestos,
        'precio_final': precio_final
    })

# Agregar repuesto a un servicio
@login_required
def agregar_repuesto(request, servicio_id):
    servicio = get_object_or_404(Servicio, id=servicio_id)
    repuestos_agregados = ServicioRepuesto.objects.select_related('repuesto').filter(servicio=servicio)
    
    if request.method == 'POST':
        form = ServicioRepuestoForm(request.POST)
        if form.is_valid():
            repuesto_servicio = form.save(commit=False)
            repuesto_servicio.servicio = servicio
            repuesto_servicio.save()
            return redirect('servicio_detalle', servicio_id=servicio.id)
    else:
        form = ServicioRepuestoForm()
    
    return render(request, 'tallerApp/agregar_repuestos.html', {
        'form': form,
        'servicio': servicio,
        'repuestos': repuestos_agregados
    })

# Repuestos
@login_required
def repuestos_view(request, repuesto_id=None):
    repuestos = Repuesto.objects.all()
    repuesto = None
    
    # Manejar edición
    if repuesto_id:
        repuesto = get_object_or_404(Repuesto, id=repuesto_id)
    
    # Manejar eliminación
    if request.method == 'POST' and 'eliminar' in request.POST:
        repuesto_id_eliminar = request.POST.get('repuesto_id')
        if repuesto_id_eliminar:
            repuesto_eliminar = get_object_or_404(Repuesto, id=repuesto_id_eliminar)
            repuesto_eliminar.delete()
            return redirect('repuestos')
    
    # Manejar creación/edición
    if request.method == 'POST':
        # Verificar si es para guardar (crear o editar)
        if 'guardar' in request.POST:
            if repuesto:
                form = RepuestoForm(request.POST, request.FILES, instance=repuesto)
            else:
                form = RepuestoForm(request.POST, request.FILES)
            
            if form.is_valid():
                try:
                    repuesto_guardado = form.save()
                    # Recargar la lista de repuestos después de guardar
                    repuestos = Repuesto.objects.all()
                    return redirect('repuestos')
                except Exception as e:
                    # Si hay un error al guardar, agregarlo al formulario
                    import traceback
                    error_msg = f'Error al guardar: {str(e)}\n{traceback.format_exc()}'
                    form.add_error(None, error_msg)
            else:
                # Si el formulario no es válido, mostrar errores
                print("Formulario no válido:")
                print(form.errors)
        else:
            # Si no es guardar, crear formulario vacío
            if repuesto:
                form = RepuestoForm(instance=repuesto)
            else:
                form = RepuestoForm()
    else:
        # GET request - mostrar formulario
        if repuesto:
            form = RepuestoForm(instance=repuesto)
        else:
            form = RepuestoForm()
    
    return render(request, 'tallerApp/repuestos.html', {
        'form': form,
        'repuestos': repuestos,
        'repuesto_editar': repuesto
    })

# Tipos de servicio
@login_required
def tipos_servicio_view(request):
    tipos_servicio = TipoServicio.objects.all()
    if request.method == 'POST':
        form = TipoServicioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tipos_servicio')
    else:
        form = TipoServicioForm()
    return render(request, 'tallerApp/tipo_servicio.html', {
        'form': form,
        'tipos_servicio': tipos_servicio
    })

# Estados de vehículo
@login_required
def estado_vehiculo_view(request):
    estados = EstadoVehiculo.objects.all()
    if request.method == 'POST':
        form = EstadoVehiculoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('estado_vehiculo')
    else:
        form = EstadoVehiculoForm()
    return render(request, 'tallerApp/estado_vehiculo.html', {
        'form': form,
        'estados': estados
    })
