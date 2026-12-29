
f = open('app.py', 'r+')
with f:
    print(f.read())
    f.write("\nprint('i am doing this froma python py')")
f.close() 