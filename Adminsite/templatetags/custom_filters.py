from django import template

register = template.Library()

@register.filter
def get_field_value(obj, field_name):
    # Support related fields and callable fields gracefully
    try:
        attr = getattr(obj, field_name)
        # Call if callable (e.g., methods)
        if callable(attr):
            return attr()
        # If it's a related object, return string representation
        return str(attr)
    except Exception:
        return ''
