from django.urls import path
from .views import (
    index,
    new_app,
    update_app,
    app_log,
    delete_app,
    apps_list,
    apikeys,
    create_apikeys,
    delete_apikeys,
    apikeys_success,
    delete_apikeys,
    analyzer,
    analyzer_all,
    analyzer_detail,
)

app_name = "application"
urlpatterns = [
    path("", index, name="index"),
    path("apps/", apps_list, name="apps_list"),
    path("apps/new/", new_app, name="new_app"),
    path("apps/edit/<int:id>/", update_app, name="update_app"),
    path("apps/delete/<int:id>/", delete_app, name="delete_app"),
    path("apps/<int:id>/", app_log, name="app_log"),
    path("apikeys/", apikeys, name="apikeys"),
    path("apikeys/new/", create_apikeys, name="create_apikeys"),
    path("apikeys/new/<int:api_id>", apikeys_success, name="apikeys_success"),
    path("apikeys/delete/<int:api_id>", delete_apikeys, name="delete_apikeys"),
    path("analyzer/", analyzer, name="analyzer"),
    path("analyzer/all/", analyzer_all, name="analyzer_all"),
    path("analyzer/<int:app_id>", analyzer_detail, name="analyzer_detail"),
]
