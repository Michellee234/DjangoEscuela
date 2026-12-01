from django.db import models


class Usuario(models.Model):
    ROLES = [
        ('ADMIN', 'Administrador'),
        ('DOCENTE', 'Docente'),
        ('TUTOR', 'Tutor'),
        ('CAPTURISTA', 'Capturista'),
    ]

    nombre = models.CharField('nombre completo', max_length=100)
    correo = models.EmailField('correo electrónico', unique=True)
    telefono = models.CharField('teléfono', max_length=15, blank=True)
    rol = models.CharField(max_length=12, choices=ROLES, default='CAPTURISTA')
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre