from django.shortcuts import get_object_or_404, render
from django.http import HttpRequest, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST, require_GET
import json
from .models import APIKey
from .decorators import require_api_key
from logger.models import Log
from application.models import ApplicationModel
from .validators import Validator

# Create your views here.


@require_POST
@csrf_exempt
def create_token(request: HttpRequest):
    req = json.loads(request.body)
    app: ApplicationModel = get_object_or_404(ApplicationModel, id=req["app_id"])

    _, key = APIKey.create_key(app, name=req["name"])

    return JsonResponse(
        {"api_key": key, "name": _.service.name, "created_at": _.created_at}
    )


@require_POST
@require_api_key
@csrf_exempt
def write_log(request: HttpRequest):

    validator = Validator(request.body)
    result, error = validator.validate()
    if error:
        print(result[0])
        return JsonResponse({"errors": result}, safe=False)
    req = json.loads(request.body)
    service: APIKey = request.api_key
    log = Log(
        service=service.service,
        name=req["name"],
        level=req["level"],
        message=req["message"],
        metadata=req.get("metadata"),
        _exception=req.get("_exception"),
    )
    # log.save()

    return JsonResponse({"msg": "log sent", "type": "success"})


@require_GET
@require_api_key
@csrf_exempt
def read_log(request: HttpRequest):
    req = json.loads(request.body)
    logs = Log.objects.filter(service=req["service_id"]).all()
    data = [
        {
            "uuid": str(log.uuid),
            "service": log.service.name,
            "timestamp": log.timestamp.isoformat(),
            "level": log.level,
            "message": log.message,
            "metadata": log.metadata,
            "exception": log._exception,
        }
        for log in logs
    ]

    return JsonResponse({"msg": "on", "logs": data})


@require_POST
@csrf_exempt
def add_new_app(request: HttpRequest):
    req = json.loads(request.body)
    app = ApplicationModel.objects.create(
        name=req["name"], description=req["description"], url=req["url"]
    )
    return JsonResponse({"msg": "ok", "new_app": app.name})


def docs(request: HttpRequest):
    return render(request, "docs.html")
