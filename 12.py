class Employee:
    def init(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def total_salary(self):
        return float(self.base_salary)


class Manager(Employee):
    def init(self, name, base_salary, bonus_percent):
        super().init(name, base_salary)
        self.bonus_percent = bonus_percent

    def total_salary(self):
        return self.base_salary * (1 + self.bonus_percent / 100)


class Developer(Employee):
    def init(self, name, base_salary, completed_projects):
        super().init(name, base_salary)
        self.completed_projects = completed_projects

    def total_salary(self):
        return self.base_salary + self.completed_projects * 500


class Intern(Employee):
    def init(self, name, base_salary):
        super().init(name, base_salary)

    def total_salary(self):
        return float(self.base_salary)


data = input().split()

role = data[0]

if role == "Manager":
    name = data[1]
    base = int(data[2])
    bonus = int(data[3])
    emp = Manager(name, base, bonus)

elif role == "Developer":
    name = data[1]
    base = int(data[2])
    proj = int(data[3])
    emp = Developer(name, base, proj)

else:
    name = data[1]
    base = int(data[2])
    emp = Intern(name, base)

print(f"Name: {emp.name}, Total: {emp.total_salary():.2f}")