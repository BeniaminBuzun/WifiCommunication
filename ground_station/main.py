import zmq

from ground_station.CommsServer import CommsServer

comms = CommsServer()


while True:
    comms.recive()

