#the students list.
students = ['zee','cecilia','amahle','maqhawe','brian','lola','nobuhle',
            'olanda','thabo','nono','musa','thembi','sipho',
           'buhle','brenda','gugue','leanni','bulelwa','ryan','loraine']

# Makiing a variable name.
name = input("what is your name: ")

#The mixture of if and else statement, and the index position
if name in students:
    position = students.index(name) + 1
    print(name,"is number",position,"in the students")
#if then
else:
    print("student not found,please check the name")