def get_num(prompt):
    while True:
        try:
            num1 = int(input(prompt))
            return num1
        except ValueError:
            print("Enter a corecct number")
def get_task(prompt):
    while True:
        task = input(prompt)
        if task:
            return task
class ToDo():
    def __init__(self):
        self.to_do_list = []
    def add_task(self, task, done):
        self.to_do_list.append({"task" : task, "done" : done})
        return 'added!!'
    def search_to_do(self, task):
        res_task = [tas for tas in self.to_do_list if task.lower() == tas["task"].lower()]
        if res_task:
            for i in res_task:
                return f'Task  : {i["task"]} ====>>  {i["done"]}'
        return 'Not found!!'
    def remove(self, task):
        self.to_do_list = [i for i in self.to_do_list if i["task"].lower() != task.lower()]
    def show(self):
        lines = [f'{i["task"]} || {i["done"]}' for i in self.to_do_list]
        return "\n".join(lines) if lines else "Empty!"
    def do_it(self, task):
        for i in self.to_do_list:
            if task.lower() == i['task'].lower():
                i['done'] = True

list1 = ToDo()
print('Hi')
while True:
    print('Select wath you want:\n\t' \
    '1.Add a task\n\t' \
    '2.Remove a task\n\t' \
    '3.Search a task\n\t' \
    '4.Show all\n\t' \
    '5.Exit')
    select = get_num(":::>>")
    if select == 1:
        task_inp = get_task('Task : ')
        print(list1.add_task(task_inp, False))
    elif select == 2:
        task_inp = get_task('Task : ')
        list1.remove(task_inp)
        print('deleted!!')
    elif select == 3:
        task_inp = get_task('Task : ')
        resualt = list1.search_to_do(task=task_inp)
        print(resualt)
        if resualt != 'Not found!!':
            do = get_num('Are you do it? (0/1)')
            if do == 1:
                list1.do_it(task_inp)
            elif do == 0:
                pass
            else:
                print('enter 0 or 1')       
    elif select == 4:
        print(list1.show(),'\n')
    elif select == 5:
        print('Bye!!')
        break
    else:
        print('1-5')