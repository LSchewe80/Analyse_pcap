# This is a sample Python script.
import sys

class A():
    pi = 3.14
    pi_list = [3.14]

    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return self.pi * (self.radius ** 2)
    def area1(self):
        return self.pi_list[0] * (self.radius ** 2)
    def show_info(self):
        return "Radius {}".format(self.radius)

class B(A):
    def __init__(self, radius, farbe):
        A.__init__(self, radius)
        self.farbe = farbe
    def ausgabe(self):
        print(self.farbe, self.radius)


def print_hi(name):
    print(f'Hi, {name}')  # Press ⌘F8 to toggle the breakpoint.

# Press the green button in the gutter to run the script.
if __name__ == '__main__':

    print_hi('PyCharm')

    radius = 0

    try:
        radius = float(input("Geben Sie den Radius ein: "))
    except OSError as err:
        print("OS error: {0}".format(err))
    #finally:
    #    print("Fehler bei der Eingabe!")
    #    sys.exit()


    obj = A(radius)
    obj1 = A(radius)

    print("Vorher Object: " + str(obj.area()))
    print("Vorher Object1: " + str(obj1.area()))
    print("")

    obj1.pi = 1
    print("Nachher Object: " + str(obj.area()))
    print("Nachher Object1: " + str(obj1.area()))
    print("")
    print("Vorher  Object: " + str(obj.area1()))
    print("Vorher  Object1: " + str(obj1.area1()))
    obj1.pi_list.clear()
    obj1.pi_list.append(1)
    print("Nachher  Object: " + str(obj.area1()))
    print("Nachher  Object1: " + str(obj1.area1()))
    print(" ")

    obj2 = B(radius,"Blau")
    obj2.ausgabe()
    print("Info's:", obj2.show_info())

