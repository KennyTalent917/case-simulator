
print('--------ПРИВЕТСТВУЮ В СИМУЛЯТОРЕ КЕЙСОВ--------')
print()
print('===============================================')
print('Кейсы: Zeus, Poseidon, Hades')
print('===============================================')
print()

# * -----------Case Zeus ---------------------------#
Zeus_case = {
'rare':['Glock', 'USP-S','P250','Dual Berettas'],
    'epic':['MAC-10','MP5','Mallard'],
    'legendary':['FAMAS','M4A4','AWP'],
    'arcane':['M9 Bayonet', 'Butterfly', 'Stiletto']
}
# * -------------------------------------------------#

# ? ---------------Case Poseidon---------------------#
Poseidon_case = {
'rare':['Five-SeveN', 'Tec-9','Desert Eagle','CZ75-Auto'],
    'epic':['MP7',' UMP-45','P90'],
    'legendary':['AK-47','AUG','Galil'],
    'arcane':['Karambit', 'Flip', 'jKommando']
}
# ? ---------------Case Poseidon---------------------#

# ! ------------------Case Hades---------------------#
Hades_case = {
'rare':['Револьвер', 'P2000'],
    'epic':['MP9','ПП-19','Nova','MAG-7', 'Akimbo Uzi'],
    'legendary':['SCAR-20','G3SG1','AKR12', 'M16'],
    'arcane':['Bowie', 'Falchion', 'Navaja', 'Skeleton']
}
# ! ------------------Case Hades---------------------#

#todo ------------- все кейсы------------------------#
cases = {
    'zeus': Zeus_case,
    'poseidon': Poseidon_case,
    'hades':Hades_case
}
#todo ------------- все кейсы------------------------#

print()
# ? -------------- шансы -------------#
import random
weights = [65, 25, 8, 2]
# ? -------------- шансы -------------#

# ! ---------------- цикл открытмя _________________#
while True:
    try:
        choice = input('Какой кейс желаете выбрать? ').lower().strip()
        result = cases[choice]
    except KeyError:
        print('введите кейс!')
        continue

    repeat = 'yes'
    while  repeat == 'yes':
        choice_rarity = random.choices(list(result.keys()), weights=weights, k=1)[0]
        choice_item = random.choice(list(result[choice_rarity]))
        print('========== РЕЗУЛЬТАТ ОТКРЫТИЯ ==========')
        print(f'Редкость: {choice_rarity}')
        print(f'Выпало: {choice_item}')
        print('========================================')
        repeat = input('Открыть еще раз?').lower().strip()
        print()
        while repeat != "yes" and repeat != 'no':
            print('введите yes или no')
            print()
            repeat = input('Открыть еще раз?').lower().strip()
    print()
# ! ---------------- цикл открытмя _________________#








