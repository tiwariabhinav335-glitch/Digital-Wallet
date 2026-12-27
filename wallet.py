class digital_wallet:
    def __init__(self):
        self.cards={}

    def authenticate(self):
        password=input("Create a password : ")
        entered_password=input("Enter password : ")
        if(password == entered_password):
            self.menu()
        else:
            return 
    
    def menu(self):
        while(True):
            print("\n-----DIGITAL WALLET-----")
            print("Please choose an option:")
            print("---Commands--")
            print("1.Add Card")
            print("2.Remove Card")
            print("3.View Cards")
            print("4.Update Card")
            print("5.Exit")

            command=input("Enter the command : ")

            if(command == "1"):
                self.add()
            elif(command == "2"):
                self.remove_cards()
            elif(command == "3"):
                self.view_cards()
            elif(command == "4"):
                self.update_cards()
            elif(command == "5"):
                print("Thank you for using Digital Wallet. Have a great day!")
                break
            else:
                print("Invalid option. Please try again.")

    def add(self):
        card_type=input("Please enter which type of card(Credit/Debit) : ")
        if(card_type == "Credit"):
            self.add_credit_cards()
        elif(card_type == "Debit"):
            self.add_debit_cards()
        else:
            print("Invalid Card Type")
        
    def add_credit_cards(self):
        print("Please enter the following details: ")
        while(True):
            name=input("Enter name : ")
            age=input("Enter age : ")
            card_num=input("Enter your Credit card number : ")
            confirmation = input("Are these details correct? (Y/N): : ").lower()
            if(confirmation == "y"):
                print("Please review your details: ")
                print("Name : ",name)
                print("Age : ",age)
                print("Card Number : ",card_num)
                self.cards[card_num]={"Name":name,
                            "Age":age,
                            "Type":"Credit"
                        }
                print("Card added successfully...")
                break
            elif(confirmation == 'n'):
                print("Enter your details correctly and try again")
            else:
                print("Invalid option. Please try again.")
    
    def add_debit_cards(self):
        print("Please enter the following details: ")
        while(True):
            name=input("Enter name : ")
            age=input("Enter age : ")
            card_num=input("Enter your debit card number : ")
            confirmation = input("Are these details correct? (Y/N): : ").lower()
            if(confirmation == "y"):
                print("Please review your details: ")
                print("Name : ",name)
                print("Age : ",age)
                print("Card Number : ",card_num)
                self.cards[card_num]={"Name":name,
                            "Age":age,
                            "Type":"Debit"
                        }
                print("Card added successfully...")
                break
            elif(confirmation == 'n'):
                print("Enter your details correctly and try again")
            else:
                print("Invalid option. Please try again.")
        
    def remove_cards(self):
        card_num=input("Enter card number : ")
        if card_num in self.cards:
            del self.cards[card_num]
            print("Card removed successfully")
        else:
            print("Card not found.")
    
    def view_cards(self):
            if(len(self.cards) == 0):
                print("No cards found.")
                return

            for card_num,details in self.cards.items():
                print("Card Number : ",card_num)
                print("Name : ",details["Name"])
                print("Age : ",details["Age"])
                print("Type",details["Type"])

    def update_cards(self):
        card_num=input("Enter the card number : ")
        if card_num in self.cards:
            print("Card found successfully.")
            print("What do you want to update : ")
            print("1.Name")
            print("2.Age")
            print("3.Card Number")
            print("4.All")
            com=input("Enter the option : ")
            if(com == "1"):
                name=input("Enter new name : ")
                self.cards[card_num]["Name"]=name
            elif(com == "2"):
                age=input("Enter new age : ")
                self.cards[card_num]["Age"]=age
            elif(com == "3"):
                new_card=input("Enter new card number : ")
                self.cards[new_card]=self.cards.pop(card_num)
            elif(com == "4"):
                name=input("Enter new name : ")
                self.cards[card_num]["Name"]=name
                age=input("Enter new age : ")
                self.cards[card_num]["Age"]=age
                new_card=input("Enter new card number : ")
                self.cards[new_card]=self.cards.pop(card_num)
            else:
                print("Invalid option")
            print("Card updated successfully.")
        else:
            print("Card not found.")

    
wallet=digital_wallet()
wallet.authenticate()
