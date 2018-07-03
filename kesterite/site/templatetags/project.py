from django import template


register = template.Library()


@register.simple_tag
def active(request, patterns):
    for pattern in patterns.split(','):
        if pattern == request.resolver_match.url_name:
            return 'active'
    return ''
