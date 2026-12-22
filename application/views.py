from django.http import HttpRequest
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Count, Sum, Q, F
from django.contrib.auth.decorators import login_required
from logger.models import Log
from api.models import APIKey
from .models import ApplicationModel
from .forms import appForm, ApiKeyForm

# Create your views here.


@login_required
def index(request: HttpRequest):
    apps = ApplicationModel.objects.all()
    logs = Log.objects.all()[:5]
    logs_count = Log.objects.all().count()
    errors = Log.objects.filter(level="ERR").all()
    return render(
        request,
        "index.html",
        {
            "title": "Overview",
            "apps": apps,
            "logs": logs,
            "logs_count": logs_count,
            "errors": errors,
        },
    )


def apps_list(request: HttpRequest):
    apps = ApplicationModel.objects.all()
    p = request.GET.get("p", 1)

    paginator = Paginator(apps, 10)
    page_obj = paginator.get_page(p)

    return render(
        request,
        "applications.html",
        {
            "apps": apps,
            "title": "Application",
            "page_obj": page_obj,
            "page_range": paginator.get_elided_page_range(number=page_obj.number),
            "elipsis": paginator.ELLIPSIS,
        },
    )


@login_required
def new_app(request: HttpRequest):
    form = appForm()
    if request.method == "POST":
        form = appForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("application:apps_list")
    return render(request, "new_app.html", {"title": "Add app", "form": form})


@login_required
def app_log(request: HttpRequest, id: int):
    app = get_object_or_404(ApplicationModel, id=id)
    logs = Log.objects.filter(service=app).all()

    return render(request, "app_log.html", {"app": app, "logs": logs})


@login_required
def update_app(request: HttpRequest, id: int):
    app = get_object_or_404(ApplicationModel, id=id)
    form = appForm(instance=app)
    if request.method == "POST":
        form = appForm(request.POST, instance=app)
        form.save()
        return redirect("application:apps_list")

    return render(
        request, "new_app.html", {"title": "Add app", "form": form, "update": True}
    )


@login_required
def delete_app(request: HttpRequest, id: int):
    app: ApplicationModel = get_object_or_404(ApplicationModel, id=id)
    app.delete()

    return redirect("application:apps_list")


@login_required
def create_apikeys(request: HttpRequest):
    form = ApiKeyForm()
    if request.method == "POST":
        form = ApiKeyForm(request.POST)
        if form.is_valid():
            api_key: APIKey = form.save(commit=False)
            api_key.hashed_key, api_key.prefix, raw_key = api_key.create_key(
                api_key.service, api_key.key_name
            )
            request.session["new_key"] = raw_key
            api_key.save()
            return redirect("application:apikeys_success", api_id=api_key.id)
    return render(request, "create_token.html", {"form": form})


@login_required
def apikeys(request: HttpRequest):
    api_keys = APIKey.objects.all()
    return render(request, "tokens.html", {"api_keys": api_keys})


@login_required
def apikeys_success(request: HttpRequest, api_id: int):
    if "new_key" in request.session:
        api = get_object_or_404(APIKey, id=api_id)
        raw_key = request.session["new_key"]
        key = request.session.pop("new_key", None)
        print(api.service)
        return render(request, "token_success.html", {"raw_key": raw_key, "api": api})
    return redirect("application:apikeys")


@login_required
def delete_apikeys(request: HttpRequest, api_id: int):
    api_key = get_object_or_404(APIKey, id=api_id)
    api_key.delete()

    return redirect("application:apikeys")


@login_required
def analyzer(request: HttpRequest):
    apps = (
        ApplicationModel.objects.annotate(
            total_errors=Count("logs", filter=Q(logs__level="ERR")),
            total_info=Count("logs", filter=Q(logs__level="INFO")),
            total_warnings=Count("logs", filter=Q(logs__level="WARN")),
            total_debug=Count("logs", filter=Q(logs__level="DEBUG")),
            total_success=Count("logs", filter=Q(logs__level="SUCCESS")),
            total_logs=Count("logs"),
        )
        .annotate(
            total_levels=(
                F("total_errors")
                + F("total_warnings")
                + F("total_info")
                + F("total_success")
                + F("total_debug")
            )
        )
        .order_by("-total_errors")[:3]
    )

    logs_grouped = (
        Log.objects.values("name", "message", "service__name", "service__id")
        .annotate(group_count=Count("uuid"))
        .order_by("-group_count")
    )
    print(logs_grouped)
    total_logs_count = Log.objects.all().count()
    return render(
        request,
        "analyzer.html",
        {   
            "title": "Analyzer",
            "apps": apps,
            "title": "analyzer",
            "logs_grouped": logs_grouped,
            "total_logs_count": total_logs_count,
        },
    )


def analyzer_all(request):
    logs_grouped = (
        Log.objects.values("name", "message", "level", "service__name", "service__id")
        .annotate(group_count=Count("uuid"))
        .order_by("-group_count")
    )

    summary = logs_grouped.aggregate(
        total_groups=Count("name"), total_occurrences=Sum("group_count")
    )

    apps = ApplicationModel.objects.all()

    return render(
        request,
        "analyzer_all.html",
        {
            "apps": apps,
            "logs_grouped": logs_grouped,
            "total_groups": summary["total_groups"],
            "total_occurrences": summary["total_occurrences"] or 0,
        },
    )


from django.db.models import Count, Max, Q


def analyzer_detail(request, app_id: int):
    app = get_object_or_404(ApplicationModel, id=app_id)

    logs = Log.objects.filter(service=app).order_by("-timestamp")

    groups = (
        Log.objects.filter(service=app)
        .values("name", "message", "level")
        .annotate(group_count=Count("uuid"), last_seen=Max("timestamp"))
        .order_by("-group_count")
    )

    summary = logs.aggregate(
        total_logs=Count("uuid"),
        total_errors=Count("uuid", filter=Q(level="ERR")),
        total_warnings=Count("uuid", filter=Q(level="WARN")),
    )

    return render(
        request,
        "analyzer_detail.html",
        {
            "app": app,
            "logs": logs,
            "groups": groups,
            "total_logs": summary["total_logs"],
            "total_groups": groups.count(),
            "total_errors": summary["total_errors"],
            "total_warnings": summary["total_warnings"],
        },
    )
