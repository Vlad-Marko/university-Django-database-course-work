from django.contrib import admin
from .models import Author, Genre, Book, Customer, Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'publication_year', 'base_price', 'discount_percent', 'stock_quantity')
    list_filter = ('publication_year', 'genres')
    search_fields = ('title',)
    filter_horizontal = ('authors', 'genres') # Зручний віджет для зв'язків ManyToMany

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name')
    search_fields = ('last_name', 'first_name')

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'registration_date')
    search_fields = ('username', 'email', 'last_name')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'created_at', 'total_amount', 'status')
    list_filter = ('status', 'created_at')
    inlines = [OrderItemInline] # Дозволяє додавати книги прямо в замовлення

admin.site.register(OrderItem)