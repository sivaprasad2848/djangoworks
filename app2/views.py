from django.shortcuts import render
from django.http import HttpResponse
VISITOR_IPS = set()
# Create your views here.
def f1(request):
    if 'count' in request.session:
        request.session['count'] += 1
    else:
        request.session['count'] = 1

    return HttpResponse("App2 is working " + str(request.session['count']))
def f2(request,name):
    if 'name_data' in request.session:
        request.session['name_data']+=name
    else:
        request.session['name_data'] = name 
    return HttpResponse( request.session['name_data'])
def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def track_visitors(request):
    ip = get_client_ip(request)

    # Only count if this session hasn't visited before
    if not request.session.get('visited', False):
        VISITOR_IPS.add(ip)  # store IP globally
        request.session['visited'] = True

    total_visitors = len(VISITOR_IPS)

    html = f"<h2>Total Unique Visitors (Server Runtime): {total_visitors}</h2><ul>"
    for ip_addr in VISITOR_IPS:
        html += f"<li>{ip_addr}</li>"
    html += "</ul>"

    return HttpResponse(html)
