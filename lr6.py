from math import ceil


class Character:
    def __init__(self, health, stamina, damage, name):
        self.health = health
        self.stamina = stamina
        self.damage = damage
        self.name = name

    def count_hits(self):
        return f'За один подход персонаж {self.name}, обладающей стаминой {self.stamina} и уроном {self.damage}, может совершить {self.stamina // self.damage} удара/ов'

    def __mul__(self, other):
        if type(self) is not type(other):
            return 'Нельзя сравнить объекты разных классов!'
        return self.damage * other.damage


class WeakEnemy(Character):
    def __init__(self, health, stamina, damage, crit_chance, name):
        super().__init__(health, stamina, damage, name)
        self.crit_chance = crit_chance

    def count_death_hits(self, other):
        return f'Персонаж {other.name} с уроном {other.damage} победит врага {self.name} со здоровьем {self.health} за {ceil(self.health / other.damage)} удара/ов'


class Boss(Character):
    def __init__(self, health, stamina, damage, phases, name):
        super().__init__(health, stamina, damage, name)
        self.phases = phases

    def count_death_hits(self, other):
        return (
            f'Персонаж {other.name} с уроном {other.damage} победит босса {self.name} со здоровьем {self.health} и {self.phases}'
            f' фазой/ами за {ceil(self.health / other.damage) * self.phases} ударов')


player = Character(20, 15, 5, "Эльф")
player2 = Character(25, 10, 7, "Дварф")
weakEnemy = WeakEnemy(10, 5, 1, 10, "Гоблин")
boss = Boss(50, 25, 10, 2, "Орк")

print(player.count_hits())
print(weakEnemy.count_death_hits(player))
print(boss.count_death_hits(player2))
print(f'Если {player.name} и {player2.name} объединят силы, то их урон будет: {player * player2}')
print(f'Если {player.name} и {weakEnemy.name} объединят силы, то их урон будет: {player * weakEnemy}')
