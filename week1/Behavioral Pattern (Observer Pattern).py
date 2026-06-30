class YouTubeChannel:
    def __init__(self):
        self.subscribers = []

    def subscribe(self, subscriber):
        self.subscribers.append(subscriber)

    def upload_video(self, title):
        print("New Video Uploaded:", title)

        for subscriber in self.subscribers:
            subscriber.notify(title)


class Subscriber:
    def __init__(self, name):
        self.name = name

    def notify(self, title):
        print(self.name, "received notification for", title)


channel = YouTubeChannel()

s1 = Subscriber("Alice")
s2 = Subscriber("Bob")

channel.subscribe(s1)
channel.subscribe(s2)

channel.upload_video("Python Design Patterns")