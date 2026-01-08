from django import template

register = template.Library()


@register.filter
def make_range(total_pages):
    """Generate a range of page numbers for pagination"""
    if total_pages <= 10:
        return range(1, total_pages + 1)
    else:
        # Show first 10 pages if there are many
        return range(1, min(11, total_pages + 1))
