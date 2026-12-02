class books:
    def __init__(self, test_number):
        self.test_number = test_number

    def method(self):
        return self.test_number

book1 = books(1)
print(book1.method())
print(book1.test_number)