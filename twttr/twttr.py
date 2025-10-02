def main():
   text = input("Input: ").lower()
   output = ''

   for c in text:
      if c not in ['a','e','i', 'o','u']:
         output += c
   print(f"Output: {output}")

main()
