class Locker:
    def __init__(self, name, pin):
        self.name = name
        self.__pin = int(pin)
        self.__closed = True
        self.__wrong = 0

    def get_wrong(self):
        return self.__wrong

    def is_closed(self):
        return self.__closed

    def __stuck(self):
        return self.__wrong >= 3

    def is_stuck(self):
        return self.__stuck()

    def close(self):
        if self.__stuck():
            print("Locker stuck.")
        elif self.__closed:
            print("Already closed.")
        else:
            self.__closed = True
            print("Closed.")

    def set_pin(self, pin):
        if self.__stuck() or self.__closed:
            print("Cannot change pin.")
        else:
            self.__pin = int(pin)
            print("Pin changed.")

    def open(self, pin):
        if self.__stuck():
            print("Locker stuck.")
        elif not self.__closed:
            print("Already open.")
        elif int(pin) != self.__pin:
            self.__wrong += 1
            print("Wrong pin.")
            if self.__stuck():
                print("Locker stuck.")
        else:
            self.__closed = False
            self.__wrong = 0
            print("Open.")

    def __str__(self):
        if self.__stuck():
            state = "stuck"
        elif self.__closed:
            state = "closed"
        else:
            state = "open"
        return f"Locker {self.name}: {state}"


def main():
    # 1.a tests
    box = Locker("A12", 4410)
    print(box)
    print(box.is_closed())
    print(box.get_wrong())
    print(box.is_stuck())
    box.close()
    box.set_pin(1000)
    print(box)

    # 1.b tests
    box.open(1111)
    print(box.get_wrong())
    box.open(2222)
    print(box.get_wrong())
    box.open(4410)
    print(box)
    print(box.get_wrong())
    print(box.is_closed())
    box.set_pin(5500)
    box.open(5500)
    box.close()
    print(box)
    box.open(4410)
    box.open(1234)
    box.open(9999)
    print(box.is_stuck())
    print(box)
    box.open(5500)
    box.close()
    box.set_pin(1)


if __name__ == "__main__":
    main()
