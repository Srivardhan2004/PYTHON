def generate_spiral_pattern(n):
    # Initialize a matrix with zeroes
    matrix = [[0 for _ in range(n)] for _ in range(n)]
    
    # Set the start value
    start_val = 1
    top, bottom, left, right = 0, n - 1, 0, n - 1

    while top <= bottom and left <= right:
        # Fill the top row
        for i in range(left, right + 1):
            matrix[top][i] = start_val
            start_val += 1
        top += 1
        
        # Fill the right column
        for i in range(top, bottom + 1):
            matrix[i][right] = start_val
            start_val += 1
        right -= 1
        
        # Fill the bottom row
        for i in range(right, left - 1, -1):
            matrix[bottom][i] = start_val
            start_val += 1
        bottom -= 1
        
        # Fill the left column
        for i in range(bottom, top - 1, -1):
            matrix[i][left] = start_val
            start_val += 1
        left += 1
    
    # Print the matrix
    for row in matrix:
        print(" ".join(map(str, row)))

# Input from user
n = int(input("Enter the number: "))
generate_spiral_pattern(n)
