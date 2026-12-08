# def our_max(first, *rest):
#     biggest = first
#     for value in rest:
#         if value > biggest:
#             biggest = value
#     return biggest

# # our_max(1, 2, 3, 4, 5)
# print(our_max(1, 2, 3, 4, 5))





def foo(x=23):
    print(x)

foo()



def foo2(x, y=42, *z):
    print(x, y, z)

foo2()
