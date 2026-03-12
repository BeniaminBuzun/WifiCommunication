import zmq

from plane.CommsClient import CommsClient


def main():
    comms = CommsClient()
    comms.send_message("hello")
    img = read_image()
    comms.send_image(img)
    comms.send_message_and_image("SOME DATA",img)

def read_image():
    with open("data/img1.jpg", "rb") as image:
        return image.read()

main()
# establishing a connection
# context = zmq.Context()
# sender = context.socket(zmq.PUSH)
# sender.connect("tcp://localhost:5555")
#
#
# def send_text(text):
#     sender.send_string(text)
#
# def send_image(img):
# while True:
#     print("Input message to be sent alongside image:",end = " ")
#
#
#
#
#     text = str(input())
#     print(text)
#
# send()
