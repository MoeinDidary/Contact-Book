from django.db import models

from account_module.models import User


# Create your models here.

class Contact(models.Model):
    owner = models.ForeignKey(User,on_delete=models.CASCADE)
    username = models.CharField(verbose_name='username', max_length=300)
    phone = models.CharField(verbose_name='phone', max_length=30)

    class Meta:
        verbose_name = 'contact'
        verbose_name_plural = 'contacts'

    def __str__(self):
        return self.username


