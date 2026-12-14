class FSObject:
    """
    A generic object in the file system.

    This is a Parent Class (Superclass) for File and Directory. It holds what
    every object has (a name) and leaves the rest to the children.
    """

    def __init__(self, name):
        self.name = name

    def get_weight(self):
        """
        Returns the weight of the object.

        This is an ABSTRACT method. It must be overridden by the subclass.
        """
        raise NotImplementedError("Subclass must implement abstract method")

    def open(self, path):
        """
        Opens the object.

        This is an ABSTRACT method. It must be overridden by the subclass.

        Args:
            path (str): The path of the directory that holds this object.
        """
        raise NotImplementedError("Subclass must implement abstract method")

    def get_info(self):
        """Returns the line that describes this object in a directory."""
        return f"{self.name} - Weight: {self.get_weight()}"
