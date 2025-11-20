def parse_input(user_input):
   """ Convert the comma separated string to be a list of float numbers"""
   """10,0,10,100"""
   try:
       numbers = [ float(x.strip()) for x in user_input.split(",") if x.strip()]
       return numbers
   except ValueError:
       # Value error - indicates wrong argument was passed for the function
       # user_input = "joseeph,7,brian,jane"
       print ("Enter only numeric values")
       return [] # ensuring there is alwayss areturn incase of the above error
   
def summarize_data(numbers):
    """Compute the count ,min, max, sum, average"""
    if not numbers:
        return {"error" : "No numbers data provided"}
    #python math methods - count, sum, min, max, average
    #sum : sums up the elements in a list of intergers / list of float
    total= sum(numbers)
    count = len(numbers) #LEN  returns size of a list i.e numbers of elements in a list
    smallest = min(numbers) # min returns the minimum value in the list
    largest = max(numbers) # max returns the maximum value in the list
    average = round(total / count, 2) # round returns a float value with a determined accuracy

    return{
        'count': count,
        'sum' : total,
        'min' : smallest,
        'max' : largest,
        'avarage' : average,
    }

def display_result(result):
    """display the summarized dictionary in a redable way"""
    print("Summary of your data")
    for key,value in result.items():
        print(f"The {key} is {value}")
# first function,main entry function
def main():
    """Main Function ; handles input and uotput printing"""
    user_input = input("Enter numbers seperated by commas:  ")
# pass user inpu to the modular function that handles  claening the input
    numbers = parse_input(user_input)
    print(numbers)
    result = summarize_data(numbers)
    print(result) #dictionary
    display_result(result)

    
if __name__ == '__main__':
    main()

