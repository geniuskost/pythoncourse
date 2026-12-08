class NewsItem:
    def __init__(self, date, title, text, image, is_hot=False):
        self.date = date
        self.title = title
        self.text = text
        self.image = image
        self.is_hot = is_hot


class Person:
    def __init__(self, name, role, bio, experience, email=''):
        self.name = name
        self.role = role
        self.bio = bio
        self.experience = experience
        self.email = email

    @property
    def initials(self):
        return ''.join(part[0] for part in self.name.split())
