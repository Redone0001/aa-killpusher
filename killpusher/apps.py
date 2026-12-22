from django.apps import AppConfig


class KillpusherConfig(AppConfig):
    name = "killpusher"
    verbose_name = "Killmail Pusher"
    default_auto_field = "django.db.models.BigAutoField"

    def ready(self):
        # AA passes INSTALLED_APPS to Celery. Discovery misses killpusher.tasks
        # when the entry is the full KillpusherConfig path.
        from . import tasks  # noqa: F401
