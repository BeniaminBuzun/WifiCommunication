import json

import zmq

class CommsClient():
    def __init__(self):
        self.context = zmq.Context()
        self.sender = self.context.socket(zmq.PUSH)
        self.sender.connect("tcp://localhost:5555")

    def send_message(self,text):
        metadata = {
            "type" : "text",
        }
        metadata_bytes = json.dumps(metadata).encode('utf-8')
        self.sender.send_multipart([metadata_bytes,text.encode('utf-8')])

    def send_image(self,img):
        metadata = {
            "type" : "img",

        }
        metadata_bytes = json.dumps(metadata).encode('utf-8')

        self.sender.send_multipart([metadata_bytes,img])
    def send_message_and_image(self,text,img):
        metadata = {
            "type" : "both",
        }
        metadata_bytes = json.dumps(metadata).encode('utf-8')

        self.sender.send_multipart([metadata_bytes,text.encode('utf-8'),img])
