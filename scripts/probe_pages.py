import urllib.request

urls = ['http://127.0.0.1:8000/','http://127.0.0.1:8000/events/','http://127.0.0.1:8000/contact/','http://127.0.0.1:8000/competitions/','http://127.0.0.1:8000/team/']
for u in urls:
    try:
        r = urllib.request.urlopen(u, timeout=5)
        print(u, r.getcode())
    except Exception as e:
        print(u, 'ERROR', e)