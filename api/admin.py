from django.contrib import admin
from django.shortcuts import redirect, render
from django.urls import reverse
from .models import APIKey

# Register your models here.

# @admin.register(APIKey)
# class ApiKeyAdmin(admin.ModelAdmin):
#     list_display = ("key_name","created_at")
#     list_display_links = None

#     def save_model(self, request, obj, form, change):
#         if obj:
#             if not change:
#                 _,key = APIKey.create_key(obj.service,obj.key_name)
#                 request.session["raw_key"] = key
#                 return

#         return super().save_model(request, obj, form, change)

#     def response_add(self, request, obj, post_url_continue=None):
#         print("raw_key" in request.session)
#         if "raw_key" in request.session:
#             print("a")
#             return redirect(
#                 reverse("admin:api_apikey_show_key")
#                 + f"?id={obj.pk}"
#             )
#         return super().response_add(request, obj, post_url_continue)

#     def get_urls(self):
#         from django.urls import path

#         urls = super().get_urls()

#         custom_urls = [
#             path(
#                 "show-key/",
#                 self.admin_site.admin_view(self.show_key),
#                 name="api_apikey_show_key"
#             ),
#         ]

#         return custom_urls + urls

#     def show_key(self,request):
#         raw_key = request.session.pop("raw_key", None)
#         if not raw_key:
#             return redirect("admin:api_apikey_changelist")

#         return render(
#             request,
#             "admin/show_key.html",
#             {
#                 "raw_key": raw_key,
#                 "opts": self.opts,
#                 "title": "Api key generator"
#             }
#         )
