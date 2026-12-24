class Customer:
    __CustomerIDs = []

    def __init__(self,fullname,age,phone_number,email,address):
        if not isinstance(age,int) or isinstance(age,bool):
            raise ValueError("Age must be a valid integer.")
        if age <= 0:
            raise ValueError("Age must be greater than zero.")
        
        self.age = age
        self.full_name = fullname

        if not isinstance(phone_number,int):
            raise ValueError("Mobile number should be a valid digits.")
        if len(str(phone_number)) != 10:
            raise ValueError("Mobile number should be of 10 digits.")
        self.phone_number = phone_number

        if not "@" in email or not ".com" in email[-4:]:
            raise ValueError("Invalid email address.")
        self.email = email
        self.address = address
        self.bank_accounts = []   #List of bank accounts
        self.customer_id = self.__generate_customer_id()

    def display_details(self): #Display customer information.
        print("Customer ID :",self.customer_id)
        print("Full Name :",self.full_name)
        print("Age :",self.age)
        print("Phone Number :",self.phone_number)
        print("Email :",self.email)
        print("Address :",self.address)
        print("Bank Accounts :",self.bank_accounts)

    def update_details(self):#Update customer information.
        while True:
            print("========== UPDATE CUSTOMER DETAILS ==========")
            print("1. Update Name\n2. Update Age\n3. Update Phone Number\n4. Update Email\n5. Update Address\n6. Back")

            choice = int(input("Enter your choice : "))
            match choice:
                case 1:
                    name = input("Enter new full name : ")
                    if not name:
                        raise ValueError("Input should not empty.")
                    self.full_name = name
                    print("Name updated successfully!")

                case 2:
                    agee = int(input("Enter new age : "))
                    if agee < 18:
                        raise ValueError("Age should not be less than 18.")
                    if not isinstance(agee,int) or isinstance(agee,bool):
                        raise ValueError("Age should be a valid integer.")
                    self.age = agee
                    print("Age updated successfully!")

                case 3:
                    phone = int(input("Enter new phone number : "))

                    if not isinstance(phone,int):
                        raise ValueError("Mobile number should be a valid digits.")
                    if len(str(phone)) != 10:
                        raise ValueError("Phone number should be of 10 digits.")
                    self.phone_number = phone
                    print("phone number updated successfully!")

                case 4:
                    Email = input("Enter a new Email : ")
                    if not "@" in Email or not ".com" in Email[-4:]:
                        raise ValueError("Invalid email address.")
                    self.email = Email
                    print("Email updated successfully!")

                case 5: 
                    Address = input("Enter new Address : ")
                    if not Address:
                        raise ValueError("Input should not empty.")
                    self.address = Address
                    print("Address updated successfully!")

                case 6:
                    print("Exited!")
                    return
                case _:
                    print("Enter a valid choice!")
                    
                    
    def add_account(self): #Add an account to the customer.
        pass

    def get_accounts(self): #Display all accounts belonging to the customer.
        pass
    
    def __generate_customer_id(self):
        if not self.__CustomerIDs:
            cID = 10000
        else:
            cID = self.__CustomerIDs[-1] + 1
        self.__CustomerIDs.append(cID)
        return cID