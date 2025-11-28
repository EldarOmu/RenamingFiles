from django.db import models


class User(models.Model):
    user_name = models.CharField(max_length=25, verbose_name="Имя пользователя")
    age = models.IntegerField(verbose_name="Возраст")
    email = models.CharField(blank=False, verbose_name="Электронный адресс")
    password = models.CharField(blank=False, verbose_name="Пароль")

    def __str__(self):
        return self.user_name, self.email

    class Meta:
        verbose_name ="Пользователь"
        verbose_name_plural = "Пользователи"



