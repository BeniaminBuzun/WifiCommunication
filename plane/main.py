import zmq

from plane.CommsClient import CommsClient


def main():
    comms.send_message("hello")
    img = read_image()
    comms.send_image(img)
    comms.send_message_and_image("SOME DATA",img)

def read_image():
    with open("data/img1.jpg", "rb") as image:
        return image.read()

ip = "localhost"
port = 5555
comms = CommsClient(ip,port)

while True:
    print("1 - send message")
    print("2 - send image")
    print("3 - send message and image")

    choice = int(input(":"))

    if choice == 1:
        message = str(input("enter message: "))
        comms.send_message(message)
    elif choice == 2:
        img = read_image()
        comms.send_image(img)
    elif choice == 3:
        message = str(input("enter message: "))
        img = read_image()
        comms.send_message_and_image(message,img)