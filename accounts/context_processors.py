def employee_sidebar(request):
    """
    Static sidebar context processor.
    Employee permissions are not used.
    """
    return {
        "sidebar_modules": []
    }