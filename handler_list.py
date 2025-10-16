import abc


class HandlerABC(abc.ABC):

    @abc.abstractmethod
    def func_list():
        pass

    @abc.abstractmethod
    def func_report():
        pass


class Handler(HandlerABC):

    def __init__(self, my_list, filt_rep):
        self.my_list: list = my_list
        self.filt_rep: str = filt_rep
        self.list_prod: dict = {}

    def func_list(
        self, group_key: str, group_values: str
    ):  # формируем словарь с ключами group_key и списками с group_values
        for row in self.my_list:
            filt_value = row.get(group_key)
            add_value = row.get(group_values)
            if filt_value in self.list_prod.keys():
                list_value = self.list_prod[filt_value]
                list_value.append(add_value)
            else:
                self.list_prod[filt_value] = [add_value]

    def func_report(self):  # исходя из --report выполняем нужное действие
        if self.filt_rep == "average":
            self.func_list("brand", "rating")
            for my_key, my_valua in self.list_prod.items():
                my_valua = [float(i) for i in my_valua]
                self.list_prod[my_key] = round(sum(my_valua) / len(my_valua), 2)
            sort_dict = sorted(self.list_prod.items(), key=lambda item: item[1])
            return sort_dict, ["brand", "rating"]
