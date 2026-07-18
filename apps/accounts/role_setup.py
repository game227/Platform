from django.apps import apps
from django.db import transaction

from .services import RoleService


@transaction.atomic
def create_default_roles():
    """Bootstrap the default roles for the academy platform."""
    return RoleService.ensure_default_roles()


def ready():
    """Hook used by app startup logic to seed default roles once migrations are applied."""
    if apps.is_installed('django.contrib.auth'):
        create_default_roles()
