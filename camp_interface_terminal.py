import sys
import time

print("Camp Kikakee™ Admissions Interface\nCopysight 2026 Camp Kikakee\n")

def Application():
    Beginning = input("Would you like to start the admissions process? Type Y or N\n")
    if Beginning == "Yes" or Beginning == "yes" or Beginning == "Y" or Beginning == "y":
        total_Cost : float = 0.0
        
        print("Starting admissions process...\n")
        time.sleep(2.0)
        
        # Get camper name
        camper_Name = input("What is the name of the person you wish to admit?\n ")
        
        # Get address
        res_Address = input("what is your current residential address?\n ")
        
        # City
        cur_City = input("What city do you live in?\n ")
        
        # State
        in_State : bool
        cur_State = input("What state do you live in?\n ")
        if cur_State.capitalize() == "Tennessee":
            in_State = True
        else:
            in_State = False
            total_Cost += 10.0
        
        # Emergency contact name and number
        con_NameNum = input("What is this camper's emergency contact?\nPlease format it as 'NAME - NUMBER'\n ")
        
        # How many days
        days_Staying = input("How many days will this campter be staying?\nPlease only put numbers.\n ")
        
        # Full or half
        full_half = input("Full-day camper or Half-day camper?\nType 1 or 2\n1 - Full-Day\n2 - Half-Day\n ")
        if full_half == int(1):
            total_Cost += 35.0
        elif full_half == 2:
            total_Cost += 20.0
        else:
            total_Cost += 35.0
        
        # Uhhhhh activities dfjnadkadk vl;dfkjsdfjiojhfjh idk I'm getting tired of naming these
        print("\nThis section will go over activities. These activities are charged for each day your camper stays.\nOnly type Y or N for these questions.\n ")
        
        will_swim : bool
        swimming = input("Will your camper be participating in swimming?\n ")
        if swimming.capitalize() == "Y":
            total_Cost += 5.0
            will_swim = True
        elif swimming.capitalize() == "N":
            will_swim = False
        else:
            will_swim = False
        
        will_canoe : bool
        canoe = input("Will your camper be participating in canoeing?\n ")
        if canoe.capitalize() == "Y":
            total_Cost += 7.5
            will_canoe = True
        elif canoe.capitalize() == "N":
            will_canoe = False
        else:
            will_canoe = False
            
        will_ride : bool
        riding = input("Will your camper be participating in horseback riding?\n ")
        if riding.capitalize() == "Y":
            total_Cost += 8.75
            will_ride = True
        elif riding.capitalize() == "N":
            will_ride = False
        else:
            will_ride = False
        
        will_craft : bool
        crafting = input("Will your camper be participating in crafts?\n ")
        if crafting.capitalize() == "Y":
            total_Cost += 4.0
            will_craft = True
        elif crafting.capitalize() == "N":
            will_craft = False
        else:
            will_craft = False
        
        # Output
        print(f"Campers name: {str(camper_Name)}")
        print(f"Residential Address: {str(res_Address)}")
        print(f"Current city: {str(cur_City)}")
        print(f"Current state: {str(cur_State)}")
        if in_State == False:
            print("It seems you are out of state. This requires an additional $10 fee.")
        print(f"Emergency contact: {con_NameNum}")
        print(f"Days staying: {days_Staying}")
        
        if will_swim == True:
            print("Camper will be swimming")
        else:
            print("Camper will not be swimming")
        
        if will_canoe == True:
            print("Camper will be canoeing")
        else:
            print("Camper will not be canoeing")
        
        if will_ride == True:
            print("Camper will be riding")
        else:
            print("Camper will not be riding")
        
        if will_craft == True:
            print("Camper will do crafts")
        else:
            print("Camper will not do crafts")
        
        print(f"Your total cost is ${float(total_Cost)} per day.\n\n")
        
        redo = input("Would you like to fill out or redo the form? Y or N\n ")
        if redo.capitalize() == "Y":
            Application()
        elif redo.capitalize() == "N":
            print("Exiting application...")
            time.sleep(5.0)
            sys.exit(0)
        
    elif Beginning == "No" or Beginning == "no" or Beginning == "N" or Beginning == "n":
        print("Shutting down application...")
        time.sleep(5.0)
        sys.exit(0)
    
    else:
        print("Input unrecognized, please use yes or no")
        Application()

Application()