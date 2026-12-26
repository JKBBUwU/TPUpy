# #Подготовительный эксперимент
# class DraftComputer:
#     components: list[str] = []

#     def __init__(self, name):
#         self.name = name


# first = DraftComputer("Учебный ПК")
# second = DraftComputer("Сервер")
# first.components.append("SSD")
# print(first.components)
# print(second.components)
# print(first.components is second.components)
# print("-------------------------------------")

# class DraftComputerFixed:
#     def __init__(self, name):
#         self.name = name
#         self.components: list[str] = []

# first_fixed = DraftComputerFixed("Учебный ПК")
# second_fixed = DraftComputerFixed("Сервер")
# first_fixed.components.append("SSD")
# print(first_fixed.components)
# print(second_fixed.components)
# print(first_fixed.components is second_fixed.components)
# print("-------------------------------------")

# alias = first_fixed
# alias.components.append("CDV")
# print("first: ",first_fixed.components)
# print("alias:", alias.components)

# #Практикум
# class DraftComputerFixed:
#     def __init__(self, name):
#         self.name = name
#         self.components: list[str] = []

#     def add_component(self, component):
#         self.components.append(component)

# print("Опыт 1")
# obj1 = DraftComputerFixed("Учебный ПК")
# obj2 = DraftComputerFixed("Сервер")

# obj1.add_component("SSD")
# DraftComputerFixed.add_component(obj2, "SSD")

# print(obj1.components)
# print(obj2.components)
# print()

# print("Опыт 2")
# print("ДО:", obj1.__dict__)
# obj1.room="204"  # type: ignore[attr-defined]
# print("obj1:", obj1.__dict__)
# print("obj2:", obj2.__dict__)
# print()

# print("Опыт 3")
# saved=obj1.components
# obj1.add_component("meow")
# print(saved)

# #Задания №3-5. Вариант 3
# class Computer:
#     """Модель компьютера с контролем состояния и списка компонентов."""
#     def __init__(self, name:str, memory_gb:int) -> None:
#         if not isinstance(name, str):
#             raise TypeError("Имя должно быть строкой")
#         cleaned_name = name.strip()
#         if cleaned_name == "":
#             raise ValueError("Имя не может быть пустым")

#         self.name: str = cleaned_name
#         self._memory_gb: int = 0
#         self.memory_gb = memory_gb
#         self._components: list[str] = []

#     @property
#     def memory_gb(self) -> int:
#         return self._memory_gb

#     @memory_gb.setter
#     def memory_gb(self, value: int) -> None:
#         if isinstance(value, bool) or not isinstance(value, int):
#             raise TypeError("Объём памяти должен быть целым числом")
#         if value <= 0:
#             raise ValueError("Объём памяти должен быть больше нуля")
#         self._memory_gb = value

#     @property
#     def components(self) -> tuple[str, ...]:
#         return tuple(self._components)

#     def add_component(self, component: str) -> None:
#         if not isinstance(component, str):
#             raise TypeError("Название компонента должно быть строкой")
#         cleaned_component = component.strip()
#         if cleaned_component == "":
#             raise ValueError("Название компонента не может быть пустым")
#         self._components.append(cleaned_component)

#     def select_components(self, prefix: str) -> list[str]:
#         """Вернуть новый список компонентов, начинающихся с prefix."""
#         if not isinstance(prefix, str):
#             raise TypeError("Префикс должен быть строкой")
#         cleaned_prefix = prefix.strip()
#         if cleaned_prefix == "":
#             raise ValueError("Префикс не может быть пустым")

#         result: list[str] = []
#         for item in self._components:
#             if item.startswith(cleaned_prefix):
#                 result.append(item)
#         return result

#     def __str__(self) -> str:
#         return f"{self.name}: {self._memory_gb} ГБ, компонентов: {len(self._components)}"

#     def __len__(self) -> int:
#         return len(self._components)

#     def __getitem__(self, index: int) -> str:
#         if isinstance(index, bool) or not isinstance(index, int):
#             raise TypeError("Индекс должен быть целым числом")
#         return self._components[index]

# #Задание №6. Тестировка
# # 1. Создание и нормализация
# def test1() -> None:
#     pc=Computer(" Учебный ПК ", 16)
#     assert pc.name == "Учебный ПК"
#     assert pc.memory_gb == 16
#     assert pc.components == ()
#     assert len (pc) == 0

# # 2.Независимость экземпляров
# def test2() -> None:
#     pc1=Computer("ПК №1", 16)
#     pc2= Computer ("ПК №2", 32)
#     pc1.add_component("SSD")
#     assert pc1.components == ("SSD",)
#     assert pc2.components == ()

# # 3. Добавление и снимок
# def test3() -> None:
#     pc = Computer("ПК", 16)
#     pc.add_component(" SSD ")
#     pc.add_component("SSD")
#     pc.add_component("GPU")
#     saved = pc.components
#     assert saved == ("SSD", "SSD", "GPU")

#     pc.add_component("RAM")
#     assert saved == ("SSD", "SSD", "GPU")
#     assert pc.components == ("SSD", "SSD", "GPU", "RAM")

#  # 4. Представление и индексы
# def test4() -> None:
#     pc = Computer("Учебный ПК", 16)
#     pc.add_component("SSD")
#     pc.add_component("GPU")
#     assert str(pc) == "Учебный ПК: 16 ГБ, компонентов: 2"
#     assert len(pc) == 2
#     assert pc[0] == "SSD"
#     assert pc[1] == "GPU"

#     try:
#         _ = pc[5]
#     except IndexError:
#         pass
#     else:
#         raise AssertionError("Ожидалось исключение IndexError")

#     empty_pc = Computer("Пустой", 8)
#     try:
#         _ = empty_pc[0]
#     except IndexError:
#         pass
#     else:
#         raise AssertionError("Ожидалось исключение IndexError")

# # 5. Корректное изменение памяти
# def test5() -> None:
#     pc = Computer("ПК", 16)
#     pc.memory_gb = 32
#     assert pc.memory_gb == 32

# # 6. Ошибочная память
# def test6() -> None:
#     pc = Computer("Сервер", 32)
#     for bad_val in (0, -8):
#         try:
#             pc.memory_gb = bad_val
#         except ValueError:
#             pass
#         else:
#             raise AssertionError("Ожидалось исключение ValueError")
#         assert pc.memory_gb == 32

#     for bad_type in ("32", True):
#         try:
#             pc.memory_gb = bad_type  # type: ignore[assignment]
#         except TypeError:
#             pass
#         else:
#             raise AssertionError("Ожидалось исключение TypeError")
#         assert pc.memory_gb == 32

#     try:
#         Computer("Сервер", 0)
#     except ValueError:
#         pass
#     else:
#         raise AssertionError("Ожидалось исключение ValueError")

#     try:
#         Computer("Сервер", True)  # type: ignore[arg-type]
#     except TypeError:
#         pass
#     else:
#         raise AssertionError("Ожидалось исключение TypeError")

# # 7.Ошибочные строки
# def test7() ->None:
#     for wrongname in ("", " "):
#         try:
#             Computer(wrongname, 16)
#         except ValueError:
#             pass
#         else:
#             raise AssertionError("Ожидалось исключение ValueError")

#     try:
#         Computer(123,16) # type: ignore[arg-type]
#     except TypeError:
#         pass
#     else:
#         raise AssertionError("Ожидалось исключение TypeError")

#     pc = Computer("ПК", 16)
#     pc.add_component("SSD")
#     for wrongcomp in ("", "   "):
#         try:
#             pc.add_component(wrongcomp)
#         except ValueError:
#             pass
#         else:
#             raise AssertionError("Ожидалось исключение ValueError")
#         assert pc.components == ("SSD",)

#     try:
#         pc.add_component(123)  # type: ignore[arg-type]
#     except TypeError:
#         pass
#     else:
#         raise AssertionError("Ожидалось исключение TypeError")
#     assert pc.components == ("SSD",)

# # 8. Свойство только для чтения
# def test8() -> None:
#     pc = Computer("ПК", 16)
#     pc.add_component("SSD")
#     try:
#         pc.components = ("GPU",)  # type: ignore[misc]
#     except AttributeError:
#         pass
#     else:
#         raise AssertionError("Ожидалось исключение AttributeError")
#     assert pc.components == ("SSD",)

# # 9.Основной случай варианта 3
# def test9() -> None:
#     pc = Computer("ПК", 16)
#     pc.add_component("SSD 256")
#     pc.add_component("GPU")
#     pc.add_component("SSD 512")
#     pc.add_component("SSD 256")

#     selected = pc.select_components("SSD")
#     assert selected == ["SSD 256", "SSD 512", "SSD 256"]
#     assert pc.components == ("SSD 256", "GPU", "SSD 512", "SSD 256")

# # 10. Особые случаи варианта 3
# def test10() -> None:
#     empty_pc = Computer("Пустой", 8)
#     assert empty_pc.select_components("SSD") == []

#     pc = Computer("ПК", 16)
#     pc.add_component("SSD 256")
#     pc.add_component("GPU")

#     assert pc.select_components("RAM") == []
#     assert pc.select_components("ssd") == []

#     selected = pc.select_components("  SSD  ")
#     assert selected == ["SSD 256"]
#     selected.append("HDD")
#     assert pc.components == ("SSD 256", "GPU")

#     for wrongprefix in ("", "   "):
#         try:
#             pc.select_components(wrongprefix)
#         except ValueError:
#             pass
#         else:
#             raise AssertionError("Ожидалось исключение ValueError")
#         assert pc.components == ("SSD 256", "GPU")

#     try:
#         pc.select_components(123)  # type: ignore[arg-type]
#     except TypeError:
#         pass
#     else:
#         raise AssertionError("Ожидалось исключение TypeError")
#     assert pc.components == ("SSD 256", "GPU")

# test1()
# test2()
# test3()
# test4()
# test5()
# test6()
# test7()
# test8()
# test9()
# test10()

# print("Все 10 тестов пройдены успешно")

# Задание №7. Эксперимент: обычный объект и __slots__
import sys


class RegularPoint:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class SlottedPoint:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


def experiments():

    reg = RegularPoint(1, 2)
    slot = SlottedPoint(1, 2)

    # 1. Изменение существующего атрибута x
    print("Эксперимент №1")
    reg.x = 10
    slot.x = 10
    print("reg.x =", reg.x, "| slot.x =", slot.x)
    print()

    # 2. Присваивание нового атрибута xx
    print("Эксперимент №2")
    reg.xx = 99
    print("xx у reg:", reg.xx)
    try:
        slot.xx = 99
    except AttributeError as err:
        print("xx у slot:", type(err).__name__)
        print()

    # 3. Наличие __dict__
    print("Эксперимент №3")
    print("__dict__ у reg:", reg.__dict__)
    try:
        print(slot.__dict__)
    except AttributeError as err:
        print("__dict__ у slot", type(err).__name__)
    print()

    # 4. Запись строки в x (проверка типов не выполняется)
    print("Эксперимент №4")
    reg.x = "meow"
    slot.x = "meow"
    print("строка в x: reg.x =", reg.x, "| slot.x =", slot.x)
    print()

    # 5. Замер памяти через sys.getsizeof()
    print("Эксперимент №5")
    print("размер reg:", sys.getsizeof(reg))
    print("размер __dict__ у reg:", sys.getsizeof(reg.__dict__))
    print("размер slot:", sys.getsizeof(slot))


experiments()
print(sys.version)
