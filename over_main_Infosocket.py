# import infoSocket               # El que me va a dar la informacion de la red y yo.
from dvdSockets.infoSocket import infoSocket as infSock


IP_ServidorLocal = '127.0.0.1'
PORT_ServerLocal = 5000

# __________________
inFoNet=infSock(puertoScan=5000)
# __________________
if infSock.esIPValida(ip='300.168.0.1'):
    print(':)')
else:
    print(':(')

# __________________
a,b,c,d=infSock.partirIP(ip='192.168.0.1')

# __________________
if inFoNet.esOpenPort('127.0.0.1', PORT_ServerLocal)==True:
    print(f'Puerto {PORT_ServerLocal} Abierto')
else:
    print(f'Puerto {PORT_ServerLocal} Cerrado')

# __________________
# Imprime __str__()
print(inFoNet)

# __________________
inFoNet.checkRedLocalFromTo(1,255)
