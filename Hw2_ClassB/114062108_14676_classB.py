N = input()
if N.find(".") != -1: # is float
    print(N + "0"*(5-(len(N)-1))) # zeros to add
else: # is int
    print("%05d" % int(N))
