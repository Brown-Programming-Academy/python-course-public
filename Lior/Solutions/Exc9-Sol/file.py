from fs_object import FSObject


class File(FSObject):
    """A file: an object with text content."""

    def __init__(self, name, content):
        super().__init__(name)
        self.content = content

    def get_weight(self):
        return len(self.content)

    def open(self, path):
        print(self.content)
