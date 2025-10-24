from django.db import models

class SiteInfo(models.Model):
    title = models.CharField(max_length=200,
                             verbose_name="название сайта")
    
    description = models.TextField(
        verbose_name="описание сайта")
    
    logo = models.ImageField(upload_to='logos/',
                             verbose_name="логотип сайта")
    
    number_site = models.CharField(
        max_length=20,
        verbose_name="Номер телефона"
    )
    email_site = models.EmailField(
        verbose_name="Электронная почта"
    )
    locate = models.CharField(
        max_length=255,
        verbose_name="Адрес"
    )

    class Meta:
        verbose_name = "Настройка сайта"
        verbose_name_plural = "Настройки сайта"

    def __str__(self):
        return self.title
