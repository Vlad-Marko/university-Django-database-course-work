from django.db import models

class Author(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвище")
    bio = models.TextField(blank=True, null=True, verbose_name="Біографія")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Назва жанру")
    description = models.TextField(blank=True, null=True, verbose_name="Опис")

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва книги")
    publication_year = models.IntegerField(verbose_name="Рік видання")
    base_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Базова ціна")
    discount_percent = models.IntegerField(default=0, verbose_name="Знижка (%)")
    stock_quantity = models.IntegerField(default=0, verbose_name="Кількість на складі")
    
    # Зв'язки "Багато-до-Багатьох". Django автоматично згенерує таблиці Book_Author та Book_Genre
    authors = models.ManyToManyField(Author, verbose_name="Автори")
    genres = models.ManyToManyField(Genre, verbose_name="Жанри")

    def __str__(self):
        return self.title

class Customer(models.Model):
    username = models.CharField(max_length=100, unique=True, verbose_name="Логін")
    password_hash = models.CharField(max_length=255, verbose_name="Хеш пароля")
    email = models.EmailField(unique=True, verbose_name="Email")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвище")
    registration_date = models.DateTimeField(auto_now_add=True, verbose_name="Дата реєстрації")

    def __str__(self):
        return self.username

class Order(models.Model):
    STATUS_CHOICES = [
        ('New', 'Нове'),
        ('Paid', 'Оплачено'),
        ('Shipped', 'Відправлено'),
        ('Delivered', 'Доставлено'),
        ('Cancelled', 'Скасовано'),
        ('Returned', 'Повернення'),
    ]
    
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="Покупець")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата оформлення")
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Підсумкова сума")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='New', verbose_name="Статус")
    delivery_address = models.TextField(verbose_name="Адреса доставки")

    def __str__(self):
        return f"Замовлення #{self.id} від {self.customer.username}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name="Замовлення")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="Книга")
    quantity = models.IntegerField(default=1, verbose_name="Кількість")
    price_at_purchase = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ціна під час покупки")

    def __str__(self):
        return f"{self.quantity}x {self.book.title} (До замовлення #{self.order.id})"