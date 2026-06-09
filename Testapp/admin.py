from django.contrib import admin

from Testapp.models import Person,Education


# Register your models here.
@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ['نام','نام_خانوادگی','سن']
@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['مدرک']