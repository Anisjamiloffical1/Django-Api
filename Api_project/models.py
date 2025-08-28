from django.db import models


class Items(models.Model):
    name = models.CharField(max_length=225)
    description = models.CharField(max_length=225)

    def __str__(self):
        return self.name + " " + self.description