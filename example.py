import srp_summarize  # import the module

uncleaned_string = "10,29,0,5,6,100"

# parse the input
cleaned_string = srp_summarize.parse_input(uncleaned_string)
print(cleaned_string)

# summarize the data
summarized_results = srp_summarize.summarize_data(cleaned_string)
print(summarized_results)

# display the result
display_result = srp_summarize.display_result(summarized_results)
print(display_result)










9
