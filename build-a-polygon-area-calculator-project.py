** start of main.py **

# Rectangle class defines a generic polygon with width and height
class Rectangle:
    def __init__(self, width, height):
        # Initialize dimensions
        self.width = width
        self.height = height

    def __str__(self):
        # String representation for debugging and logging
        return f"Rectangle(width={self.width}, height={self.height})"

    def set_width(self, width):
        # Update width
        self.width = width

    def set_height(self, height):
        # Update height
        self.height = height

    def get_area(self):
        # Calculate area: width * height
        return self.width * self.height

    def get_perimeter(self):
        # Calculate perimeter: 2 * (width + height)
        return 2 * (self.width + self.height)

    def get_diagonal(self):
        # Calculate diagonal using Pythagorean theorem
        return (self.width ** 2 + self.height ** 2) ** 0.5

    def get_picture(self):
        # Return ASCII representation of the shape
        if self.width > 50 or self.height > 50:
            return "Too big for picture."
        return ("*" * self.width + "\n") * self.height

    def get_amount_inside(self, shape):
        # Calculate how many times another shape fits inside this one (no rotation)
        return (self.width // shape.width) * (self.height // shape.height)


# Square class inherits from Rectangle, enforcing equal width and height
class Square(Rectangle):
    def __init__(self, side):
        # Initialize both width and height with the same side length
        super().__init__(side, side)

    def __str__(self):
        # String representation for debugging and logging
        return f"Square(side={self.width})"

    def set_side(self, side):
        # Update both width and height simultaneously
        self.width = side
        self.height = side

    def set_width(self, width):
        # Override to maintain square integrity
        self.set_side(width)

    def set_height(self, height):
        # Override to maintain square integrity
        self.set_side(height)


# Example usage and test cases
rect = Rectangle(10, 5)
print(rect.get_area())            # Expected: 50
rect.set_height(3)
print(rect.get_perimeter())      # Expected: 26
print(rect)                       # Expected: Rectangle(width=10, height=3)
print(rect.get_picture())        # Expected: 3 lines of 10 asterisks

sq = Square(9)
print(sq.get_area())             # Expected: 81
sq.set_side(4)
print(sq.get_diagonal())         # Expected: ~5.656854
print(sq)                        # Expected: Square(side=4)
print(sq.get_picture())          # Expected: 4 lines of 4 asterisks

rect.set_height(8)
rect.set_width(16)
print(rect.get_amount_inside(sq))  # Expected: 8


** end of main.py **

