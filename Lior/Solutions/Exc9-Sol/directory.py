from file import File
from fs_object import FSObject

CREATE_FILE = 1
CREATE_DIR = 2
OPEN_OBJECT = 3
BACK = 0


class Directory(FSObject):
    """A directory: an object that holds other objects (files and directories)."""

    def __init__(self, name):
        super().__init__(name)
        self.items = {}  # name -> FSObject

    def get_weight(self):
        # Every item knows its own weight, no matter if it is a file or a directory
        weight = 0

        for item in self.items.values():
            weight += item.get_weight()

        return weight

    def get_info(self):
        # Reuse the parent's line and add what only a directory has
        return f"{super().get_info()}; Items: {len(self.items)}"

    def open(self, path=""):
        """Enters the directory and runs its menu until the user goes back."""
        my_path = f"{path}/{self.name}" if path else self.name

        while True:
            print(f"{30 * '#'}\nYou are here: {my_path}\n{30 * '#'}")
            self.show_content()
            op_code = self.choose_op()

            try:
                if op_code == CREATE_FILE:
                    self.create_file()
                elif op_code == CREATE_DIR:
                    self.create_dir()
                elif op_code == OPEN_OBJECT:
                    self.open_item(my_path)
                elif op_code == BACK:
                    return
            except FileNotFoundError as error:
                print(error)

    def show_content(self):
        for item in self.items.values():
            print(item.get_info())

    def choose_op(self):
        while True:
            try:
                op_code = int(input(f"""
Please choose action:
{CREATE_FILE}: Create new file
{CREATE_DIR}: Create new directory
{OPEN_OBJECT}: Open file/directory
{BACK}: Back to previous directory (or exit):
"""))

                if not BACK <= op_code <= OPEN_OBJECT:
                    raise ValueError("No such action")

                return op_code
            except ValueError:
                # Raised by int() for non numbers, or by us for numbers out of range
                print("Wrong input")

    def check_name(self, name):
        """
        Checks that a new object can get this name.

        Raises:
            ValueError: If the name is empty.
            FileExistsError: If the name is already taken in this directory.
        """
        if name.strip() == "":
            raise ValueError("Name cant be empty")

        if name in self.items:
            raise FileExistsError(f"{name} already exist in directory")

    def read_new_name(self, kind):
        """Asks the user for a name until a legal one is given."""
        while True:
            name = input(f"Please insert {kind} name: ")

            try:
                self.check_name(name)
                return name
            except (ValueError, FileExistsError) as error:
                print(error)

    def add(self, obj):
        self.check_name(obj.name)
        self.items[obj.name] = obj

    def create_file(self):
        name = self.read_new_name("file")
        content = input("Insert content: ")
        self.add(File(name, content))

    def create_dir(self):
        name = self.read_new_name("directory")
        self.add(Directory(name))

    def open_item(self, path):
        """
        Opens an item of this directory, chosen by the user.

        Raises:
            FileNotFoundError: If there is no item with that name.
        """
        name = input("Insert object name: ")

        if name not in self.items:
            raise FileNotFoundError(f"404: {name} not found")

        # File or Directory? We don't care: each one knows how to open itself
        self.items[name].open(path)
