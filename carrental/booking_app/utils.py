from django.contrib.auth.decorators import user_passes_test

def owner_required(view_func):
    decorater_view_func=user_passes_test(
        lambda u:u.is_authenticated and u.groups.filter(name='Carowner').exists()
    )(view_func)
    return decorater_view_func


def customer_required(view_func):
    decorater_view_func=user_passes_test(
        lambda u:u.is_authenticated and not u.groups.filter(name='Carowner').exists()
    )(view_func)
    return decorater_view_func
    