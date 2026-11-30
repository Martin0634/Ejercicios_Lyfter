class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def print_data(func):
            def wrapper(*args):
                print("Function info:")
                result = func(*args)
                print(f"Function parameters: {args}")
                print(f"Function return: {result}")
            return wrapper
    
    @print_data
    def show_details(self):
        print(f"Rectangle Width: {self.width} inches")
        print(f"Rectangle Height: {self.height} inches")


def main():
    rectangle = Rectangle(6,7)
    rectangle.show_details()

if __name__ == '__main__':
    main()