import sys

try:
    f = open('C:\\Users\\hilal\\IdeaProjectsStudents\\Python_Tutorial\\rafiya\\distance_formula_class_9th_icse.json','r+')
    s = f.readline()
    i = int(s.strip())
    print(i)
except OSError as err:
    print("OS error:", err)
except ValueError:
    print("Could not convert data to an integer.")
except Exception as err:
    print(f"Unexpected {err=}, {type(err)=}")
    raise