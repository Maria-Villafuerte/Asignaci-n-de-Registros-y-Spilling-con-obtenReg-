class RegisterAllocator:
    def __init__(self, num_registers=3):
        # Simulamos registros: R1 ... Rn
        self.registers = {f"R{i+1}": None for i in range(num_registers)}
        self.memory = {}  # para guardar spills

    def get_register(self, variable):
        # Si la variable ya está en un registro
        for reg, var in self.registers.items():
            if var == variable:
                return reg

        # Si hay un registro libre
        for reg, var in self.registers.items():
            if var is None:
                self.registers[reg] = variable
                return reg

        # Si no hay libres → hacer spill
        return self.spill_and_assign(variable)

    def spill_and_assign(self, variable):
        # Estrategia simple: escoger el primer registro ocupado
        reg, spilled_var = next(iter(self.registers.items()))
        # Guardar en memoria
        self.memory[spilled_var] = f"Mem[{spilled_var}]"
        # Reemplazar en el registro
        self.registers[reg] = variable
        print(f"Spilling {spilled_var} → {self.memory[spilled_var]}")
        return reg

    def __str__(self):
        return f"Registers: {self.registers}\nMemory: {self.memory}"


# ------------------ PRUEBA ------------------

alloc = RegisterAllocator(num_registers=3)

# Simulación con variables a, b, c, d
print("Asignando a:", alloc.get_register("a"))
print("Asignando b:", alloc.get_register("b"))
print("Asignando c:", alloc.get_register("c"))
print(alloc)  # Aquí ya están llenos los registros
print("Asignando d:", alloc.get_register("d"))  # Provoca spill
print(alloc)
