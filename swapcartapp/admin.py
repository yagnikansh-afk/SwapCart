from django.contrib import admin
from .models import *


@admin.register(User)
class ShowUsers(admin.ModelAdmin):
    list_display = [
        "name",
        "email",
        "password",
        "dateJoined",
        "UserImage",
        "timestamp"
    ]
    list_filter = ["dateJoined", "timestamp"]
    search_fields = ["name", "email"]
    list_editable = ["email", "password"]


@admin.register(Country)
class ShowCountry(admin.ModelAdmin):
    list_display = ["name"]
    search_fields = ["name"]


@admin.register(State)
class ShowStates(admin.ModelAdmin):
    list_display = [
        "country",
        "name"
    ]
    list_filter = ["country"]
    search_fields = [
        "name",
        "country__name"
    ]


@admin.register(City)
class ShowCity(admin.ModelAdmin):
    list_display = [
        "state",
        "name"
    ]
    list_filter = ["state"]
    search_fields = [
        "name",
        "state__name"
    ]


@admin.register(UserProfile)
class ShowUserProfile(admin.ModelAdmin):
    list_display = [
        "user",
        "phoneNo",
        "address",
        "UserProfileImage"
    ]
    search_fields = [
        "user__name",
        "phoneNo"
    ]


@admin.register(ItemCategory)
class ShowItemCategory(admin.ModelAdmin):
    list_display = [
        "catName"
    ]
    search_fields = [
        "catName"
    ]


@admin.register(Item)
class ShowItems(admin.ModelAdmin):
    list_display = [
        "user",
        "name",
        "category",
        "price",
        "condition",
        "uploadDate",
        "ItemImage",
        "timestamp"
    ]

    list_filter = [
        "category",
        "condition"
    ]

    search_fields = [
        "name",
        "category__catName",
        "user__name"
    ]

    list_per_page = 10


@admin.register(ProductCart)
class ShowProductCart(admin.ModelAdmin):
    list_display = [
        "user",
        "item",
        "price",
        "quantity",
        "orderId",
        "orderStatus",
        "timestamp"
    ]

    list_filter = [
        "orderStatus"
    ]

    search_fields = [
        "user__name",
        "orderId",
        "item__name"
    ]


@admin.register(Order)
class ShowOrders(admin.ModelAdmin):
    list_display = [
        "user",
        "item",
        "quantity",
        "totalPrice",
        "orderDate",
        "deliveryDate",
        "status",
        "timestamp"
    ]

    list_filter = [
        "status",
        "orderDate"
    ]

    search_fields = [
        "user__name",
        "item__name"
    ]


@admin.register(Payment)
class ShowPayments(admin.ModelAdmin):
    list_display = [
        "user",
        "order",
        "amount",
        "paymentMode",
        "paymentStatus",
        "paymentDate",
        "timestamp"
    ]

    list_filter = [
        "paymentMode",
        "paymentStatus"
    ]

    search_fields = [
        "user__name",
        "order__id"
    ]


@admin.register(Feedback)
class ShowFeedback(admin.ModelAdmin):
    list_display = [
        "user",
        "item",
        "rating",
        "comment",
        "reviewDate",
        "timestamp"
    ]

    list_filter = [
        "rating"
    ]

    search_fields = [
        "user__name",
        "item__name",
        "comment"
    ]


@admin.register(ContactUs)
class ShowContactUs(admin.ModelAdmin):
    list_display = [
        "name",
        "email",
        "subject",
        "phone",
        "message",
        "createdAt"
    ]

    list_filter = [
        "createdAt"
    ]

    search_fields = [
        "name",
        "email",
        "subject",
        "phone"
    ]


admin.site.site_header = "SwapCart Administration"
admin.site.site_title = "SwapCart Admin"
admin.site.index_title = "Welcome To SwapCart Dashboard"