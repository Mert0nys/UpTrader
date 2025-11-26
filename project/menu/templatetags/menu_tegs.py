from django import template
from menu.models import MenuItem
from django.urls import reverse

register = template.Library()

@register.inclusion_tag('menu/menu.html')
def draw_menu(menu_name):
    items = MenuItem.objects.filter(menu_name=menu_name)
    return {'items': items}

def get_active_items(items, active_url):
    active_items = []
    for item in items:
        if item.url == active_url or (item.url == '' and reverse(item.url) == active_url):
            active_items.append(item)
            active_items.extend(get_active_items(item.children.all(), active_url))
    return active_items

@register.simple_tag
def is_active(item_url, current_url):
    # Проверяем, является ли текущий URL активным
    return item_url == current_url or (item_url == '' and reverse(item_url) == current_url)