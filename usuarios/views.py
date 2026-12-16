from django.urls import reverse_lazy
from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    PermissionRequiredMixin,
    UserPassesTestMixin
)

from django.contrib.auth.models import Group
from django.contrib.auth.views import LoginView, LogoutView

from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)

from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser

from .models import MiUsuario
from .serializer import MiUsuarioSerializer
from .forms import MiUsuarioCreateForm, MiUsuarioUpdateForm


# API REST DE USUARIOS

class MiUsuarioViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = MiUsuario.objects.all()
    serializer_class = MiUsuarioSerializer
    permission_classes = [IsAdminUser]


# PERMISOS DE ADMINISTRACIÓN

class AdministradorMixin(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    UserPassesTestMixin
):

    def test_func(self):
        return self.request.user.is_superuser


# CRUD MANUAL DE USUARIOS (CBV)

# Listado de usuarios
class MiUsuarioListView(AdministradorMixin, ListView):
    model = MiUsuario
    permission_required = 'usuarios.view_miusuario'
    template_name = 'usuarios/listado_usuarios.html'
    context_object_name = 'usuarios'


# Detalle de usuario
class MiUsuarioDetailView(AdministradorMixin, DetailView):
    model = MiUsuario
    permission_required = 'usuarios.view_miusuario'
    template_name = 'usuarios/detalle_usuario.html'
    context_object_name = 'usuario'


# Crear usuario
class MiUsuarioCreateView(AdministradorMixin, CreateView):
    model = MiUsuario
    permission_required = 'usuarios.add_miusuario'
    form_class = MiUsuarioCreateForm
    template_name = 'usuarios/formulario_usuario.html'
    success_url = reverse_lazy('listado_usuarios')


# Editar usuario
class MiUsuarioUpdateView(AdministradorMixin, UpdateView):
    model = MiUsuario
    permission_required = 'usuarios.change_miusuario'
    form_class = MiUsuarioUpdateForm
    template_name = 'usuarios/formulario_usuario.html'
    success_url = reverse_lazy('listado_usuarios')

    def get_queryset(self):
        return MiUsuario.objects.filter(is_superuser=False)


# Eliminar usuario
class MiUsuarioDeleteView(AdministradorMixin, DeleteView):
    model = MiUsuario
    permission_required = 'usuarios.delete_miusuario'
    template_name = 'usuarios/eliminar_usuario.html'
    success_url = reverse_lazy('listado_usuarios')

    def get_queryset(self):
        return MiUsuario.objects.filter(
            is_superuser=False,
            is_staff=False
        )


# AUTENTICACIÓN DE USUARIOS

# Inicio de sesión
class IniciarSesionView(LoginView):
    template_name = 'usuarios/login.html'


# Cierre de sesión
class CerrarSesionView(LogoutView):
    next_page = reverse_lazy('inicio')


# Registro de nuevos usuarios
class RegistroUsuarioView(CreateView):
    model = MiUsuario
    form_class = MiUsuarioCreateForm
    template_name = 'usuarios/registro.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):

        # Buscar el grupo de usuarios del diario
        grupo = Group.objects.filter(
            name='Usuarios del diario'
        ).first()

        if grupo is None:
            form.add_error(
                None,
                'El grupo de usuarios no está configurado.'
            )
            return self.form_invalid(form)

        # Guardar el usuario
        respuesta = super().form_valid(form)

        # Asignar el grupo automáticamente
        self.object.groups.add(grupo)

        return respuesta
