from pkg_resources import *

from django.db import models

class Update(models.Model):
    """
    Model for storing the updates
    """
    package = models.CharField(max_length=2000, null=False, unique=True)
    installed = models.CharField(max_length=16, null=False)
    available = models.CharField(max_length=16, null=False)

    def __unicode__(self):
        """
        String representation method.
        """
        return self.package + ' [' + self.installed + ']'

    class Meta:
        """
        Meta.
        """
        ordering = ['-checked']

    def is_updateable(self):
        """
        Custom property indicating whether an update is available.
        """
        return True if parse_version(self.installed) < parse_version(self.available) else False

    is_updateable.boolean = True
