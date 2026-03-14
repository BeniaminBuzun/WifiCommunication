import json
import zmq
import time
class CommsServer():

    def __init__(self,ip,port):
        self.context = zmq.Context()
        self.receiver = self.context.socket(zmq.PULL)
        self.address = 'tcp://%s:%d'%(ip,port)
        self.receiver.bind(self.address)

    def recive(self,messages):
        parts = self.receiver.recv_multipart()
        metadata = json.loads(parts[0])

        if metadata["type"] == "both":
            messages.append(parts[1].decode('utf-8'))
            timestamp = time.strftime("%Y%m%d-%H%M%S")
            with open(f"data/recived_{timestamp}.jpg", "wb") as f:
                f.write(parts[2])
                print(f"saved image as {timestamp}")

        elif metadata["type"] == "text":
            messages.append(parts[1].decode('utf-8'))
        elif metadata["type"] == "img":
            timestamp = time.strftime("%Y%m%d-%H%M%S")
            with open(f"data/recived_{timestamp}.jpg", "wb") as f:
                f.write(parts[1])
                print(f"saved image as {timestamp}")
