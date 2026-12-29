
class Vendor:

    def __init__(self, vendor_id, vendor_name, email):
        self.vendor_id = vendor_id
        self.vendor_name = vendor_name
        self.email = email

    def display_vendor_details(self):
        print("Vendor ID:", self.vendor_id)
        print("Vendor Name:", self.vendor_name)
        print("Email:", self.email)


# Creating vendor objects

vendor1 = Vendor(
    "V001",
    "ABC Technologies",
    "abc@example.com"
)

vendor2 = Vendor(
    "V002",
    "XYZ Solutions",
    "xyz@example.com"
)

vendor1.display_vendor_details()

print("----------------")

vendor2.display_vendor_details()


