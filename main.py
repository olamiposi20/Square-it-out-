def advanced_square_analyzer():
    print("=== Advanced Square Value Analyzer ===")
    
    try:
        start = int(input("Enter the starting number: "))
        end = int(input("Enter the ending number: "))
        
        if start > end:
            print("Starting number should be less than or equal to ending number.")
            return
        
        # Create dictionary with number: square pairs
        number_squares = {num: num ** 2 for num in range(start, end + 1)}
        
        # Separate odd and even squares
        even_data = {num: square for num, square in number_squares.items() if square % 2 == 0}
        odd_data = {num: square for num, square in number_squares.items() if square % 2 != 0}
        
        # Display results in a formatted way
        print(f"\n{'Number':<10} {'Square':<10}")
        print("-" * 20)
        for num, square in number_squares.items():
            print(f"{num:<10} {square:<10}")
        
        print(f"\nEVEN SQUARES:")
        print(f"{'Number':<10} {'Square':<10}")
        print("-" * 20)
        for num, square in even_data.items():
            print(f"{num:<10} {square:<10}")
        
        print(f"\nODD SQUARES:")
        print(f"{'Number':<10} {'Square':<10}")
        print("-" * 20)
        for num, square in odd_data.items():
            print(f"{num:<10} {square:<10}")
        
        # Summary
        print(f"\nSUMMARY:")
        print(f"Range: {start} to {end}")
        print(f"Total numbers processed: {len(number_squares)}")
        print(f"Even squares: {len(even_data)}")
        print(f"Odd squares: {len(odd_data)}")
        print(f"Even squares list: {list(even_data.values())}")
        print(f"Odd squares list: {list(odd_data.values())}")
        
    except ValueError:
        print("Please enter valid integers.")

# Run the advanced version
advanced_square_analyzer()