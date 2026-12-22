from django.urls import path
from .views import write_log, read_log, create_token, docs

app_name = "api"
urlpatterns = [
    path("ingest/", write_log, name="write_log"),
    path("query/", read_log, name="read_log"),
    path("token/", create_token, name="create_token"),
    path("docs/", docs, name="docs"),
    # path('app/new/',add_new_app,name='add_new_app'),
]
