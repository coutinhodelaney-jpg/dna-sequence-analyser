# DNA sequence analyzer 

print("Welcome to DNA seqeunce analyzer")

# Take DNA input
dna = input("Enter a DNA sequence (A, T, G, C only:)").upper()

# Validate DNA sequence
valid = True
for base in dna:
    if base not in "ATGC" :
        valid =  False
        break
    
    if not valid:
        print("Invalid DNA sequence. Only A, T, G, C are allowed.")
    else:
        print("Valid DNA sequence")
        
    # Count each base
    a = dna.count("A")
    t = dna.count("T")
    g = dna.count("G")
    c = dna.count("C")
    
    print("\n Base counts:")
    print("A", a)
    print("T:", t)
    print("G:", g)
    print("C:", c)
    
    # GC content calculation
    gc_content = ((g+c)/len(dna)) * 100
    print("\n gc content:", round(gc_content, 2), "%")