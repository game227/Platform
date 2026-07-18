from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import Signal, receiver

from .services import ProfileService, ensure_account_profile_for_user

account_profile_ready = Signal()


@receiver(post_save, sender=get_user_model())
def notify_account_profile_created(sender, instance, created, **kwargs):
    """Create or sync a profile when a user is created."""
    if created:
        ensure_account_profile_for_user(instance)
        ProfileService().get_or_create_profile(instance)
        account_profile_ready.send(sender=sender, user=instance)


def register_signals():
    """Keeps the account signal registration explicit for app startup."""
    return None
