
from django import template

register = template.Library()


@register.filter
def has_perm(user, permission_name):

    if not user or not user.is_authenticated:
        return False

    return (
        user.is_superuser
        or user.has_perm(permission_name)
    )
