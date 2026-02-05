"""
 ======================================================================
 Module: polygon_area_calculator.py
 ======================================================================

 This file contains the facilities to calculate any polygon are

 Author : Améluc Ahognidjè <ameluc.ahognidje@protonmail.com>
 Date : 2026-02-03
 Version : 2.0.0
"""

from typing import Self

class Rectangle:
    """
     A rectangle class that helps create said object with the correct properties.
    """

    def __init__(self: Self, width: int, height: int) -> None:
        self.width = width
        self.height = height

    def __str__(self: Self) -> str:
        return f"Rectangle(width={self.width}, height={self.height})"

    def set_width(self: Self, number: int) -> None:
        """
         A method to change the width of the newly created polygon.

         Parameters
         ----------
            number : int
                the number to change the width to.
        """

        self.width = number

    def set_height(self: Self, number: int) -> None:
        """
         A method to change the height of the newly created polygon.

         Parameters
         ----------
         number : int
             the number to change the height to.
        """

        self.height = number

    def get_area(self: Self) -> int:
        """
         A method to calculate the area of the newly created polygon.

         Returns
         -------
             int: the calculated area.
        """

        return self.width * self.height

    def get_perimeter(self: Self) -> int:
        """
         A method to calculate the perimeter of the newly created polygon.

         Returns
         -------
             int: the calculated perimeter.
        """

        return (self.width + self.height) * 2

    def get_diagonal(self: Self) -> int:
        """
         A method to calculate the diagonal of the newly created polygon.

         Returns
         -------
             int: the calculated diagonal.
        """

        return ((self.width ** 2) + (self.height ** 2)) ** 0.5

    def get_picture(self: Self) -> str:
        """
         A method to generate the shape of the newly created polygon.

         Returns
         -------
             str: a formated string representing the polygon.
        """

        if self.width > 50 or self.height > 50:
            return "Too big for picture."

        return "\n".join(["".join(["*" for x in range(self.width)]) for y in range(self.height)])

    def get_amount_inside(self: Self, shape: Self | Square) -> int:
        """
         A method to get the amount the number of times
         the passed in shape could fit inside the shape (with no rotations).

         Parameters
         ----------
         shape : Rectangle or Square
             the number to change the width to.

         Returns
         -------
             int: the amount of the passed in shape inside the container.
        """

        return (self.width // shape.width) * (self.height // shape.height)

class Square(Rectangle):
    """
     A square class that helps create said object with the correct properties.
     It is a child class of the Rectangle class.
    """

    def __init__(self: Self, side: int) -> None:
        self.side = side

        super().__init__(self.side, self.side)

    def __str__(self: Self) -> str:
        return f"Square(side={self.side})"

    def set_side(self: Self, number: int) -> None:
        """
         A method to change the side of the newly created polygon.
         Since this is a square it also set the width & the the height.

         Parameters
         ----------
         number : int
             the number to change the sides to.
        """

        self.side = number
        self.width = number
        self.height = number

    def set_width(self: Self, number: int) -> None:
        """
         A method to change the side of the newly created polygon.
         Since this is a square it also set the width & the the height.
         It is an override of the method inherited from the parent class.

         Parameters
         ----------
         number : int
             the number to change the sides to.
        """

        self.side = number
        self.width = number
        self.height = number

    def set_height(self: Self, number: int) -> None:
        """
         A method to change the side of the newly created polygon.
         Since this is a square it also set the width & the the height.
         It is an override of the method inherited from the parent class.

         Parameters
         ----------
         number : int
             the number to change the sides to.
        """

        self.side = number
        self.width = number
        self.height = number
