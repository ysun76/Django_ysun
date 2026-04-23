from django.http import HttpResponse
import logging

logger = logging.getLogger(__name__)

# Create your views here.

def index(request):
    response = """<html><body><p>User Model Sample Code</p>
    <p>This sample project has no user interface - it is all about playing with data models.</p>
    <p>If you have created a superuser account, you can visit the <a href="/admin">Admin</a> pages.</p>
    <p>This sample code is available at
    <a href="https://github.com/csev/dj4e-samples">
    https://github.com/csev/dj4e-samples</a></p>
    </body></html>"""
    return HttpResponse(response)

def hello_there(request):
    import datetime
    now = datetime.datetime.now()
    html = f"<h1>Hello there!</h1><p>Es ist jetzt {now.strftime('%H:%M:%S')}.</p>"
    return HttpResponse(html)

