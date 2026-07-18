from django.core.management.base import BaseCommand

from apps.accounts.services import RoleService


class Command(BaseCommand):
    help = 'Create the default roles for the academy platform.'

    def handle(self, *args, **options):
        roles = RoleService.ensure_default_roles()
        self.stdout.write(self.style.SUCCESS(f'Created or updated {len(roles)} roles.'))
