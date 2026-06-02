Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#18.join()
a="python","full","stack"
"".join(a)
'pythonfullstack'
" ".join(a)
'python full stack'
#19.formatting
a=10
b=20
print(a+b)
30
print("the sum is",a+b)
the sum is 30
a="vjw"
print("the city is",a)
the city is vjw
b="python"
print("the course is,b")
the course is,b
print("the course is",b)
the course is python
#20.concatenation
a="python"
b="course"
print(a+b)
pythoncourse
print(a+" "+b)
python course
print(a,b)
python course
fname="rupa"
lname="sri"
print(fname,lname)
rupa sri
print(fname+" "+lname)
rupa sri
print(fname.title()+" "+lname.title())
Rupa Sri
print((fname+" "+lname).title())
Rupa Sri
print(fname.capitalize()+ " "+lname.capitalize())
Rupa Sri
>>> print((fname+" "+lname).capitalize())
Rupa sri
>>> #21.format method()
>>> a="motu"
>>> b="patlu"
>>> print("hello {}{}".format(a,b))
hello motupatlu
>>> print("hello {} {}".format(a,b))
hello motu patlu
>>> print("hello {} hello {}".format(a,b))
hello motu hello patlu
>>> c=123
>>> d=232
>>> print("hello {} {}".format(c,d))
hello 123 232
>>> print("hello {} hello {}".format(c,d))
hello 123 hello 232
>>> g="python"
print(>>> h=232
>>> print("hello {} hi {}".format(g,h))
hello python hi 232
>>> print("hello {}\nhello {}".format(g,h))
hello python
hello 232
>>> print("hello {}\thello {}".format(g,h))
hello python	hello 232
>>> #22.fstring-formatting string
>>> a="micky"
>>> b="mouse"
>>> print(f"hello {a}{b}")
hello mickymouse
print(f"hi {a} {b}")
hi micky mouse
print(f"hi {a} hello {b}")
hi micky hello mouse
