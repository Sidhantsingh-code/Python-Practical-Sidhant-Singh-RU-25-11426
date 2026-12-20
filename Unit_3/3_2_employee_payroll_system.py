class Employee:
    def __init__(self,emp_id,name,department,base_salary):
        self.emp_id,self.name,self.department=emp_id,name,department
        self.base_salary=float(base_salary)
    def calculate_salary(self): return self.base_salary
    def display_info(self): return f"{self.emp_id} | {self.name} | {self.department}"

class FullTimeEmployee(Employee):
    def __init__(self,emp_id,name,department,base_salary,hra,da,bonus):
        super().__init__(emp_id,name,department,base_salary)
        self.hra,self.da,self.bonus=hra,da,bonus
    def calculate_salary(self): return self.base_salary+self.hra+self.da+self.bonus

class PartTimeEmployee(Employee):
    def __init__(self,emp_id,name,department,hourly_rate,hours):
        super().__init__(emp_id,name,department,0)
        self.hourly_rate,self.hours=hourly_rate,hours
    def calculate_salary(self): return self.hourly_rate*self.hours

class Intern(Employee):
    def __init__(self,emp_id,name,department,stipend,attendance_factor):
        super().__init__(emp_id,name,department,0)
        self.stipend,self.attendance_factor=stipend,attendance_factor
    def calculate_salary(self): return self.stipend*self.attendance_factor

def main():
    employees=[
        FullTimeEmployee("E101","Aarav","IT",30000,6000,3000,2500),
        PartTimeEmployee("E102","Meera","Support",400,60),
        Intern("E103","Kabir","Development",12000,.90),
        FullTimeEmployee("E104","Riya","HR",28000,5600,2800,1500)
    ]
    print("MONTHLY PAYROLL REPORT")
    total=0
    for employee in employees:
        salary=employee.calculate_salary(); total+=salary
        print(employee.display_info(),f"| Salary: Rs. {salary:,.2f}")
    print(f"Total monthly expenditure: Rs. {total:,.2f}")

if __name__ == "__main__": main()
