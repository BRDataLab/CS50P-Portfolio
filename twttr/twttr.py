def main():
   text = input("Input: ")
   output = ''

   for c in text:
      if c.lower() not in ['a','e','i', 'o','u']:
         output += c
   print(f"Output: {output}")

main()
