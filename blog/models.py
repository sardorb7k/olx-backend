from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=200, unique=True)
    image = models.ImageField(upload_to="images/category", null=True)

    def __str__(self) -> str:
        return self.name
    
    def get_absolute_url(self):
        return reverse('category_post', args=[self.slug])


class Location(models.TextChoices):
    TASHKENT = "Toshkent", _("Toshkent")
    ANDIJAN = "Andijon", _("Andijon")
    BUKHARA = "Buxoro", _("Buxoro")
    FERGHANA = "Farg'ona", _("Farg'ona")
    JIZZAKH = "Jizzax", _("Jizzax")
    KHOREZM = "Xorazm", _("Xorazm")
    NAMANGAN = "Namangan", _("Namangan")
    NAVOI = "Navoiy", _("Navoiy")
    QASHQADARYO = "Qashqadaryo", _("Qashqadaryo")
    KARAKALPAKSTAN = "Qoraqalpog'iston", _("Qoraqalpog'iston")
    SAMARKAND = "Samarqand", _("Samarqand")
    SIRDARYO = "Sirdaryo", _("Sirdaryo")
    SURKHANDARYO = "Surxandaryo", _("Surxandaryo")


class CommonProperties(models.Model):
    title = models.CharField(max_length=240)
    slug = models.SlugField(max_length=255, unique=True, blank=False, null=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=50, decimal_places=2)
    agreement = models.BooleanField(default=False, null=True)
    
    image1 = models.ImageField(upload_to='images', blank=False, null=True)
    image2 = models.ImageField(upload_to='images', blank=True, null=True)
    image3 = models.ImageField(upload_to='images', blank=True, null=True)
    image4 = models.ImageField(upload_to='images', blank=True, null=True)
    image5 = models.ImageField(upload_to='images', blank=True, null=True)
    image6 = models.ImageField(upload_to='images', blank=True, null=True)

    author = models.CharField(max_length=250, blank=False, null=True)
    author_email = models.EmailField(max_length=254, blank=True, null=True)  
    author_phone_number = models.CharField(max_length=12, blank=False, null=True)  

    watches = models.IntegerField(default=0)  
    location = models.CharField(max_length=50, choices=Location.choices, default=Location.TASHKENT)

    created_at = models.DateTimeField(default=timezone.now, null=True)

    class Meta:
        abstract = True


class CommonPropertiesWithYear(CommonProperties):
    year = models.PositiveIntegerField(blank=False, null=True)

    class Meta:
        abstract = True


class Transport(CommonPropertiesWithYear):
    car_model = models.CharField(max_length=100, blank=False, null=True)  
    way = models.CharField(max_length=100, blank=False, null=True)  
    transmission = models.CharField(
        max_length=50,
        choices=[
            ('Mexanik', 'Mexanik'),
            ('Avtomat', 'Avtomat'),
            ('Boshqa', 'Boshqa')
        ],
        default='Mexanik'
    )
    color = models.CharField(max_length=50, blank=False, null=True)  
    quality = models.CharField(
        max_length=50,
        choices=[
            ('Yaxshi', 'Yaxshi'),
            ('O`rtacha', 'O`rtacha'),
            ('Ta`mir talab', 'Ta`mir talab')
        ],
        default='Yaxshi'
    )
    transport_type = models.CharField(
        max_length=50,
        choices=[
            ('Yengil avtomobil', 'Yengil avtomobil'),
            ('Yuk mashinasi', 'Yuk mashinasi'),
            ('Avtobus', 'Avtobus'),
            ('Suv transporti', 'Suv transporti'),
        ],
        default='Yengil avtomobil'
    )
    category = models.CharField(max_length=100, default="transport", null=True)

    def __str__(self) -> str:
        return self.title


class House(CommonPropertiesWithYear):
    rooms = models.IntegerField(default=1, blank=False, null=True)  
    field = models.IntegerField(default=0, blank=False, null=True)  
    floor = models.IntegerField(default=1, blank=False, null=True)  
    height = models.IntegerField(default=0, blank=False, null=True)  
    mebel = models.BooleanField(default=False, null=True)

    house_type = models.CharField(
        max_length=50,
        choices=[
            ('Kvartira', 'Kvartira'),
            ('Uy', 'Uy'),
            ('Ijara', 'Ijara'),
        ],
        default='Kvartira'
    )
    
    quality = models.CharField(
        max_length=50,
        choices=[
            ('Evrota`mir', 'Evrota`mir'),
            ('Yaxshi', 'Yaxshi'),
            ('O`rtacha', 'O`rtacha'),
            ('Ta`mir talab', 'Ta`mir talab'),
            ('Qora Suvoq', 'Qora Suvoq'),
            ('Buziladigan', 'Buziladigan'),
        ],
        default='Yaxshi'
    )

    category = models.CharField(max_length=100, default="kochmas-mulk", null=True)

    def __str__(self) -> str:
        return self.title


class Buyum(CommonProperties):
    thing_type = models.CharField(
        max_length=50,
        choices=[
            ('Sport', 'Sport'),
            ('Musiqa', 'Musiqa'),
            ('Antikvar kolleksiya', 'Antikvar kolleksiya'),
            ('Kitob', 'Kitob'),
            ('Elektronika', 'Elektronika'),
            ('Mebel', 'Mebel'),
            ('Boshqa', 'Boshqa'),
        ],
        default='Sport'
    )
    category = models.CharField(max_length=100, default="buyumlar", null=True)

    def __str__(self) -> str:
        return self.title
    

class Hayvon(CommonProperties):
    animal_type = models.CharField(
        max_length=50,
        choices=[
            ('Itlar', 'Itlar'),
            ('Mushuklar', 'Mushuklar'),
            ('Akvarium baliqlari', 'Akvarium baliqlari'),
            ('Qushlar', 'Qushlar'),
            ('Kemiruvchilar', 'Kemiruvchilar'),
            ('Boshqa', 'Boshqa'),
        ],
        default='Itlar'
    )
    category = models.CharField(max_length=100, default="hayvonlar", null=True)

    def __str__(self) -> str:
        return self.title
    

class Xizmat(CommonProperties):
    service_type = models.CharField(
        max_length=50,
        choices=[
            ('Moliya', 'Moliya'),
            ('Qurilish', 'Qurilish'),
            ('Tozalash', 'Tozalash'),
            ('Yetkazib berish', 'Yetkazib berish'),
            ('Enaga', 'Enaga'),
            ('Boshqa', 'Boshqa'),
        ],
        default='Moliya'
    )
    category = models.CharField(max_length=100, default="xizmatlar", null=True)

    def __str__(self) -> str:
        return self.title
        