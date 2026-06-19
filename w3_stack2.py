# stack use class
class Stack:
    def __init__(self):
        self.stack = []

    def push(self,value):
        self.stack.append(value)
    def pop(self):
        if len(self.stack) == 0:
            print('Stack is empty')
        else:
            value = self.stack.pop()
            print(f'Pop element is: {value}')
    def peek(self):
        if len(self.stack) == 0:
            print('Stack is empty')
        else:
            print(f'Peek element is: {self.stack[-1]}')
    def is_empty(self):
        if len(self.stack) == 0:
            print('Stack is empty')
        else:
            print('Stack is not empty.')
    def size(self):
        print(f'Size of stack: {len(self.stack)}')
    def display(self):
        print(f'Stack elements are: {self.stack}')

my_stack = Stack()
my_stack.push('A')
my_stack.push('B')
my_stack.push('C')

my_stack.pop()
my_stack.peek()
my_stack.is_empty()
my_stack.size()
my_stack.display()