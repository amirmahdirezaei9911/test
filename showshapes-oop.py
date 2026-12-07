


# والد - کلاس: شکل هندسی
class GeometricShape:

    def __init__(self, name):
        self.name = name
 
    def area(self):
        pass

    def perimeter(self):
        pass

    def draw(self):
        pass

    # نمایش نام، مساحت، محیط و شکل
    def info(self):
        print("\nShape == ", self.name)
        print("Area == ", round(self.area(), 2))
        print("Perimeter ==", round(self.perimeter(), 2))
        print("======= Drawing =======")
        self.draw()


# کلاس: مربع -  فرزند
class Square(GeometricShape):

    def __init__(self, side):
        super().__init__("Square")
        self.side = side

    # مساحت 
    def area(self):
        return self.side * self.side

    # محیط  
    def perimeter(self):
        return 4 * self.side

    # رسم با ستاره
    def draw(self):
        for i in range(self.side):
            print("* " * self.side)


# کلاس : مستطیل -  فرزند
class Rectangle(GeometricShape):

    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    # مساحت
    def area(self):
        return self.width * self.height

    # محیط
    def perimeter(self):
        return 2 * (self.width + self.height)

    # رسم با ستاره
    def draw(self):
        for i in range(self.height):
            print("* " * self.width)


# کلاس : مثلث -  فرزند
class Triangle(GeometricShape):

    def __init__(self, base, height):
        super().__init__("Triangle")
        self.base = base
        self.height = height

    # مساحت
    def area(self):
        return 0.5 * self.base * self.height


    def perimeter(self):
        side = (self.height ** 2 + (self.base / 2) ** 2) ** 0.5
        return self.base + 2 * side

    # رسم با ستاره
    def draw(self):
        for i in range(1, self.height + 1):
            print(" " * (self.height - i) + "* " * i)


# کلاس : دایره - فرزند  

PI = 3.14159

class Circle(GeometricShape):

    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    # مساحت 
    def area(self):
        return PI * self.radius ** 2

    # محیط 
    def perimeter(self):
        return 2 * PI * self.radius

    # رسم با ستاره
    def draw(self):
        r = self.radius
        for y in range(-r, r + 1):
            line = ""
            for x in range(-r, r + 1):
                if x * x + y * y <= r * r + r:
                    line += "* "
                else:
                    line += "  "
            print(line)


def main():
    # لیست اشکال ساخته‌شده
    shapes = []

    while True:
        # نمایش 
        print("\n--- Shapes Menu ---")
        print("1. Square")
        print("2. Rectangle")
        print("3. Triangle")
        print("4. Circle")
        print("5. Show all shapes")
        print("0. Exit")

        choice = input("Choose: ")

        # ساخت شکل
        if choice == "1":
            side = int(input("Side: "))
            shape = Square(side)
        elif choice == "2":
            w = int(input("Width: "))
            h = int(input("Height: "))
            shape = Rectangle(w, h)
        elif choice == "3":
            b = int(input("Base: "))
            h = int(input("Height: "))
            shape = Triangle(b, h)
        elif choice == "4":
            r = int(input("Radius: "))
            shape = Circle(r)

        # نمایش همه اشکال قبلی
        elif choice == "5":
            
            for s in shapes:
                s.info()
            continue

        # خروج
        elif choice == "0":
            print("Goodbye!")
            break


        else:
            print("Invalid option.")
            continue

        # ذخیره شکل
        shapes.append(shape)
        shape.info()


main()


#  ** amir mahdi rezaei **