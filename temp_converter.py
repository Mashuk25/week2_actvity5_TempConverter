class TempConverter:
    def user_input(self): # get user input
        temp = input("Enter temperature value to be converted (e.g., C25 or F77): ")

        if temp == '': # check for empty input
            raise ValueError("Input can't be empty")

        if temp[0] not in ('C', 'F'): # validate prefix
            raise ValueError("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")

        return temp

    def cel_to_far(self, celsius):
        celsius_value = float(celsius[1:]) # extract numeric part
        fahrenheit = round((celsius_value * 9/5) + 32, 2) # conversion formula
        return f"{celsius} degrees Celsius is converted to {fahrenheit} degrees Fahrenheit" # return result string

    def far_to_cel(self, fahrenheit):
        fahrenheit_value = float(fahrenheit[1:])
        celsius = round((fahrenheit_value - 32) * 5/9, 2)
        return f"{fahrenheit} degrees Fahrenheit is converted to {celsius} degrees Celsius"


# ---- MAIN PROGRAM ----
converter = TempConverter() # create object of TempConverter class
temp_input = converter.user_input() # get user input

if temp_input[0] == 'C':
    print(converter.cel_to_far(temp_input)) # convert Celsius to Fahrenheit

elif temp_input[0] == 'F':
    print(converter.far_to_cel(temp_input)) # convert Fahrenheit to Celsius
