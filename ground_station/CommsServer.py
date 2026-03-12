import json
import zmq
import time
class CommsServer():

    def __init__(self):
        self.context = zmq.Context()
        self.receiver = self.context.socket(zmq.PULL)
        self.receiver.bind("tcp://localhost:5555")

    def recive(self):
        parts = self.receiver.recv_multipart()
        metadata = json.loads(parts[0])

        if metadata["type"] == "both":
            print(parts[1].decode('utf-8'))
            timestamp = time.strftime("%Y%m%d-%H%M%S")
            with open(f"data/recived_{timestamp}.jpg", "wb") as f:
                f.write(parts[2])

        elif metadata["type"] == "text":
            print(parts[1].decode('utf-8'))

        elif metadata["type"] == "img":
            timestamp = time.strftime("%Y%m%d-%H%M%S")
            with open(f"data/recived_{timestamp}.jpg", "wb") as f:
                f.write(parts[1])
