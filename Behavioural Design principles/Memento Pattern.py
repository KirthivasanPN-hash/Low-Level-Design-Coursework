#  Undo/Redo problem statement
"""
A text editor where the user can undo changes, such as text addition, deletion,
or formatting. The editor stores snapshots of its state (text content)
after each change, enabling the user to revert to previous states.

Provide undo/redo functionality or state restoration without exposing
the object's internal state and breaking encapsulation


Consider Momento class:
here the content exists

Also Originator
will have the basic functions

Caretaker will have the state handling

"""
# Memento
class Editor:
    def __init__(self, content: str):   # fix: __int__ -> __init__
        self._content = content

    def get_content(self):
        return self._content


# Originator
class TextEditor:
    def __init__(self):
        self._content = ""

    def write(self, text: str):
        self._content = text

    def save(self) -> Editor:
        return Editor(self._content)    # fix: Editor(...) not self.Editor(...)

    def restore(self, memento: Editor):  # fix: name 'memento' (typo ok but clearer)
        self._content = memento.get_content()

    def get_content(self) -> str:
        return self._content


# Caretaker
class CareTaker:
    def __init__(self):                  # fix: _init_ -> __init__
        self.history: list[Editor] = []

    def save_state(self, editor: TextEditor):
        self.history.append(editor.save())

    def undo(self, editor: TextEditor):
        if not self.history:
            return False
        # remove latest snapshot, restore previous if any
        self.history.pop()
        if self.history:
            editor.restore(self.history[-1])   # fix: call on instance, not class
        else:
            editor.write("")  # optional: clear editor when history is empty
        return True


# demo
if __name__ == '__main__':
    editor = TextEditor()
    caretaker = CareTaker()

    editor.write("Initial commit")
    caretaker.save_state(editor)
    print(editor.get_content())

    editor.write("Update after first commit")
    caretaker.save_state(editor)
    print(editor.get_content())

    caretaker.undo(editor)
    print(editor.get_content())




