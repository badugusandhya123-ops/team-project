class SMS:
    def __init__(self, cap):
        self.open = []
        self.resolved = []
        self.capacity = cap

    def enqueueMail(self, data):
        if len(self.open) < self.capacity:
            self.open.append(data)
            print(f"\nIssue raised - {data}")
        else:
            print("Overloaded issues")
            self.transferMail()

    def transferMail(self):
        if len(self.open) == 0 and len(self.resolved) == 0:
            print("Inbox is empty")

        elif len(self.resolved) != self.capacity:
            while self.open:
                popped = self.open.pop()
                self.resolved.append(popped)
                print(f"Transferred - {popped} from open to resolved")

        else:
            self.dequeueMail()

    def dequeueMail(self):
        if len(self.resolved) == 0:
            print("Inbox is empty")
        else:
            newpopped = self.resolved.pop()
            print(f"Deleted issue {newpopped}")


CRM = SMS(5)

CRM.enqueueMail("login")
CRM.enqueueMail("exam")
CRM.enqueueMail("logout")
CRM.enqueueMail("reports")
CRM.enqueueMail("profile")
