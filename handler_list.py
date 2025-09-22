class Handler:

    def __init__(self, my_list, filt_rep):
        self.my_list = my_list
        self.filt_rep = filt_rep
        self.list_stud = {}

    def func_list(
        self, group_key, group_values
    ):  # формируем словарь с ключами group_key и списками с group_values
        for row in self.my_list:
            filt_value = row.get(group_key)
            add_value = row.get(group_values)
            if filt_value in self.list_stud.keys():
                list_value = self.list_stud[filt_value]
                list_value.append(add_value)
            else:
                self.list_stud[filt_value] = [add_value]

    def func_report(self):  # исходя из --report выполняем нужное действие
        if self.filt_rep == "average":
            self.func_list("student_name", "grade")
            for my_key, my_valua in self.list_stud.items():
                my_valua = [int(i) for i in my_valua]
                self.list_stud[my_key] = round(sum(my_valua) / len(my_valua), 2)
            sort_dict = sorted(self.list_stud.items(), key=lambda item: item[1])
            return sort_dict, ["student_name", "grade"]
