import logging

from django.core.management.base import BaseCommand

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Log a permission violation example for the authorization layer.'

    def add_arguments(self, parser):
        parser.add_argument('message', nargs='?', default='Permission violation logged.')

    def handle(self, *args, **options):
        logger.warning(options['message'])
        self.stdout.write(self.style.SUCCESS('Permission violation logged.'))
