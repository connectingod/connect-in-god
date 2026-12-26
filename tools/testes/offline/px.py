import socket,threading
def p(a,b):
    try:
        while (d:=a.recv(65536)):b.sendall(d)
    except OSError:pass
    for x in(a,b):
        try:x.shutdown(2)
        except OSError:pass
def h(c):
    d=b''
    while b'\r\n\r\n' not in d:
        x=c.recv(4096)
        if not x:return
        d+=x
    if not any(k in d for k in(b'www.gstatic.com',b'fonts.g')):c.sendall(b'HTTP/1.1 403 X\r\n\r\n');c.close();return
    try:s=socket.create_connection(('127.0.0.1',8443))
    except OSError:c.sendall(b'HTTP/1.1 502 X\r\n\r\n');c.close();return
    c.sendall(b'HTTP/1.1 200 OK\r\n\r\n');threading.Thread(target=p,args=(c,s),daemon=True).start();p(s,c)
l=socket.socket();l.setsockopt(1,2,1);l.bind(('127.0.0.1',8444));l.listen(50)
while 1:threading.Thread(target=h,args=(l.accept()[0],),daemon=True).start()
