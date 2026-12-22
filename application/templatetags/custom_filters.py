from django import template
from django.db.models import Count
from logger.models import Log

register = template.Library()


@register.filter(name="count_logs")
def count_logs(value):
    log_count = Log.objects.filter(service=value).all().count()
    return log_count


@register.filter(name="count_logs")
def count_logs(value, level="ALL"):
    logs = Log.objects.filter(service=value).all()
    if level != "ALL":
        print(Log.objects.values("level").annotate(total=Count("uuid")))
        return logs.filter(level=level).count()

    return logs.count()
