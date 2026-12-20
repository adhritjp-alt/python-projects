# class IOString:
#     def __init__(self):
#         self.str1 = ""

#     def get_string(self):
#         self.str1 = input("Enter string: ")

#     def Print_string(self):
#         print("Result is: ", self.str1.upper())

# str1 = IOString()

# str1.get_string()
# str1.Print_string()
# class Employee:

#     def __init__(self):
#         print("Employee created...")

#     def __del__(self):
#         print("Destroyer called...")

# def Create_obj():
#     print("Making object...")
#     obj = Employee()
#     print("Function end...")
#     return obj

# print("Calling Create_obj function...")
# obj = Create_obj()
# print("Program end...")

class pair_elements:

    def twosum(self, nums, target):
        lookup = {}

        for i, num in enumerate(nums):
            if target - num in lookup:
                return(lookup[target - num], i)
            lookup[num] = i

value = int(input("Enter sum for which you want to make this search : "))
result = pair_elements().twosum((10, 20, 30, 40, 50, 70), value)
if result:
    print("index1=%d, index2=%d" % result)
else:
    print("No two elements add up to ", value)