def calculate_product(number, product):
    product *= number
    #variable name mismatch. above it was named calculate_sum, it's looking for calculate_product
    return product

def main():
    try: # Missing ":" here
        numbers = [1, 2, 3, 4, 5, 6]
        product = 1 # missing "=" here, it didn't know what to do with "1"
        for number in numbers:
            product = calculate_product(number, product)    
        print(f'The product of the numbers is: {product}') 
                                                           
        print(f'The last number multipled was: {numbers[5]}') #Indexes start at 0, not 1, asking for 6 instead
    except IndexError as e: # Missing ":" here                #of 5 resulted in an out of bounds error
        print(f'Run-time error: {e}')

    print("Completed by, Leah Williams")

if __name__ == '__main__':
    main()