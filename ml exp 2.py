import copy

# Training dataset defined inside code
data = [
    ["Sunny", "Warm", "Normal", "Strong", "Warm", "Same", "Yes"],
    ["Sunny", "Warm", "High", "Strong", "Warm", "Same", "Yes"],
    ["Rainy", "Cold", "High", "Strong", "Warm", "Change", "No"],
    ["Sunny", "Warm", "High", "Strong", "Cool", "Same", "Yes"]
]

def is_consistent(h, example):
    for i in range(len(h)):
        if h[i] != '?' and h[i] != example[i]:
            return False
    return True

def candidate_elimination(data):
    
    num_attributes = len(data[0]) - 1
    
    # Initialize S and G
    S = ['Ø'] * num_attributes
    G = [['?'] * num_attributes]

    print("Initial Specific Boundary S:", S)
    print("Initial General Boundary G:", G)
    print("------------------------------------------------")

    for example in data:
        attributes = example[:-1]
        label = example[-1]

        if label == "Yes":  # Positive example
            
            # Remove inconsistent hypotheses from G
            G = [g for g in G if is_consistent(g, attributes)]

            # Generalize S
            for i in range(num_attributes):
                if S[i] == 'Ø':
                    S[i] = attributes[i]
                elif S[i] != attributes[i]:
                    S[i] = '?'

        else:  # Negative example
            
            new_G = []
            for g in G:
                if is_consistent(g, attributes):
                    for i in range(num_attributes):
                        if g[i] == '?':
                            if attributes[i] != S[i]:
                                new_h = g.copy()
                                new_h[i] = S[i]
                                new_G.append(new_h)
                else:
                    new_G.append(g)

            G = new_G

        print("After example:", example)
        print("S:", S)
        print("G:", G)
        print("------------------------------------------------")

    return S, G

# Run algorithm
S_final, G_final = candidate_elimination(data)

print("\nFinal Specific Boundary S:")
print(S_final)

print("\nFinal General Boundary G:")
for g in G_final:
    print(g)
