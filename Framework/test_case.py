# To create TC
# dont overcomplicate, simple and clean!!!

class TestCase:
    def __init__(self,test_id, name, command, expected, status="NOT RUN"):
        self.test_id = test_id
        self.name = name
        self.command = command
        self.expected = expected
        self.status = status
    
    def display(self):
        print(f"{self.test_id} | {self.name} | {self.status}")


TC = TestCase("TC001",'Hello Test',"Just to display", "Hello")
TC.display()