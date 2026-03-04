import csv
def find_s(training_data):
    # Initialize hypothesis with most specific values
    hypothesis = None
    
    for example in training_data:
        if example[-1] == "Yes":  # Consider only positive examples
            if hypothesis is None:
                hypothesis = example[:-1]
            else:
                for i in range(len(hypothesis)):
                    if hypothesis[i] != example[i]:
                        hypothesis[i] = "?"
    
    return hypothesis
# Training dataset
training_data = [
    ["Sunny", "Warm", "Normal", "Strong", "Warm", "Same", "Yes"],
    ["Sunny", "Warm", "High", "Strong", "Warm", "Same", "Yes"],
    ["Rainy", "Cold", "High", "Strong", "Warm", "Change", "No"],
    ["Sunny", "Warm", "High", "Strong", "Cool", "Same", "Yes"]
]
# Run FIND-S
final_hypothesis = find_s(training_data)
print("Final Hypothesis:", final_hypothesis)
