class DjangoAppsRouter:
    """
    Routes built-in Django apps (auth, admin, sessions, etc.) to the 'default' DB,
    and your custom apps (e.g., 'myapp') to the 'legacy' DB.
    """

    django_apps = [
        'admin',
        'auth',
        'contenttypes',
        'sessions',
        'messages',
        'staticfiles',
        'authenti',
    ]

    def db_for_read(self, model, **hints):
        if model._meta.app_label in self.django_apps:
            return 'analytics'
        return 'default'

    def db_for_write(self, model, **hints):
        if model._meta.app_label in self.django_apps:
            return 'analytics'
        return 'default'

    def allow_relation(self, obj1, obj2, **hints):
        db_list = ('default', 'analytics')
        if obj1._state.db in db_list and obj2._state.db in db_list:
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label in self.django_apps:
            return db == 'analytics'
        else:
            return db == 'default'
