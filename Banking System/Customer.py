def isvalidEmail(email):
    if not isinstance(email, str):
        raise ValueError("Email must be string.")
    if any(char.isspace() for char in email):
        return False
    if not "@" in email:
        return False
    if not "." in email:
        return False
    if not ".com" in email[-4:] and not ".in" in email[-3:]:
        return False
    if "@" in email:
        if email.count("@") > 1:
            return False
        for i in range(len(email)):
            if email[i] == "@":    # 'i' will store index of @ in email.
                break
        if email[i+1] == ".":
            return False
    if email[0] == "@" or email[-1] == "@" or email[0] == ".":
        return False
    for i in range(len(email)):
        if not email[i].isalnum():
            if not email[i+1].isalnum():
                return False
    return True

class Customer:
    __CustomerIDs = []
    digits = "0123456789"
    special_characters = ""
    for i in list(range(33,48)) + list(range(58,65)) + list(range(91,97)) + list(range(123,127)): #Generates string of all special characters excluding space.
        special_characters += chr(i)
    
    def __init__(self,fullname,age,phone_number,email,address):

        if not isinstance(fullname,str) or not fullname.strip():
            raise ValueError("Input name must be a string.")
        for i in fullname:
            if i in self.special_characters:
                raise ValueError("Name does not contains any special character.")
            if i in self.digits:
                raise ValueError("Name does not contains numbers.")
            
        self.full_name = fullname
        
        if not isinstance(age,int) or isinstance(age,bool):
            raise ValueError("Age must be a valid integer.")
        if age < 18:
            raise ValueError("Age must be greater than 17.")
        if age>100:
            raise ValueError("Age must be less than hundred.")
        
        self.age = age

        if not isinstance(phone_number,str):
            raise ValueError("Mobile number should be a valid digits.")
        if not phone_number.isdigit() or len(phone_number) != 10:
            raise ValueError("Mobile number should be of 10 digits.")
        self.phone_number = phone_number

        if not isvalidEmail(email):
            raise ValueError("Invalid email.")
        self.email = email
        
        if not isinstance(address,str) or not address.strip():
            raise ValueError("Input address must be a string.")
        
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
            print("\n========== UPDATE CUSTOMER DETAILS ==========")
            print("1. Update Name\n2. Update Age\n3. Update Phone Number\n4. Update Email\n5. Update Address\n6. Back")

            try:
                choice = int(input("Enter your choice : "))
            except ValueError:
                print("Please enter a valid choice!")
                continue
            match choice:
                case 1:
                    name = input("Enter new full name : ")
                    if not name.strip():
                        print("Name should be string!")
                        continue
                    for i in name:
                        if i in self.special_characters:
                            print("Name does not contains any special character.")
                            break
                        if i in self.digits:
                            print("Name does not contains numbers.")
                            break
                    else:
                        self.full_name = name
                        print("Name updated successfully!")

                case 2:
                    try:
                        agee = int(input("Enter new age : "))
                    except ValueError:
                        print("Age should be valid digits.")
                        continue
                    if agee < 18:
                        print("Age should not less than 18.")
                        continue
                    if agee > 100:
                        print("Age must be less than hundred.")
                        continue
                    
                    self.age = agee
                    print("Age updated successfully!")

                case 3:
                    phone = input("Enter new phone number : ")

                    if len(phone) != 10 or not phone.isdigit():
                        print("Phone number should be of 10 digits.")
                        continue
                    self.phone_number = phone
                    print("phone number updated successfully!")

                case 4:
                    Email = input("Enter a new Email : ")
                    if not isvalidEmail(Email):
                        print("Invalid email address.")
                        continue
                    self.email = Email
                    print("Email updated successfully!")

                case 5: 
                    Address = input("Enter new Address : ")
                    if not Address.strip():
                        print("Input should not empty.")
                        continue
                    self.address = Address
                    print("Address updated successfully!")

                case 6:
                    print("Exited!")
                    return
                case _:
                    print("Enter a valid choice!")
                    
                    
    def add_account(self,account): #Add an account to the customer.
        if account in self.bank_accounts:
            print("Account already exist!")
            return
        self.bank_accounts.append(account)
        print("Account added successfully!")

    def get_accounts(self): #Display all accounts belonging to the customer.
        if self.bank_accounts:
            print("======== All accoounts ========")
            for account in self.bank_accounts:
                print(account)
        else:
            print("Account not found!")
    
    def __generate_customer_id(self):
        if not self.__CustomerIDs:
            cID = 10000
        else:
            cID = self.__CustomerIDs[-1] + 1
        self.__CustomerIDs.append(cID)
        return cID