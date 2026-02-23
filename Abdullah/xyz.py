class date:
    def __init__(self, a, b, c):
        self.d = a
        self.m = b
        self.y = c

    def day(self):
        print("Day =", self.d)

    def Month(self):
        print("Month =", self.m)

    def Year(self):
        print("Year =", self.y)

    def monthName(self):
        months = ["Jan", "Feb", "Mar", "April", "May", "June",
                  "July", "Aug", "Sep", "Oct", "Nov", "Dec"]
        print("Month Name =", months[self.m - 1])

    def inLeapYear(self):
        if (self.y % 4 == 0 and self.y % 100 != 0) or (self.y % 400 == 0):
            print("It is Leap Year")
        else:
            print("It is not Leap Year")


d1 = date(3, 8, 2000)
d1.day()
d1.Month()
d1.Year()
d1.monthName()
d1.inLeapYear()
