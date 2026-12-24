price = float(input('Введіть ціну товару '))
quantity = int(input('Введіть кількість товару '))
full_price = price*quantity
DELIVERY = 150
final_check = full_price+DELIVERY
print(f'Фінальна ціна {final_check:.2f}')

# 3.1
# FUEL_PRICE = 72.5
# CONSUMPTION_PER_100KM = 10
# trip_lenght = float(input('Введіть відстань для подорожі(км) '))
# travaled_distance = trip_lenght/100
# consumed_fuel = travaled_distance*CONSUMPTION_PER_100KM
# final_price = consumed_fuel*FUEL_PRICE
# full_trip = trip_lenght//10
# lacked_lenght = trip_lenght % 10
# print(f'Витрачено палива: {consumed_fuel} , витраченно грошей: {final_price} ,проїхано повних десятків: {full_trip} , {lacked_lenght}')

# 3.2
# initials = str(input('Введіть своє прізвище та ім\'я: '))
# initials=initials.strip()
# initials=initials.title()
# print(f'{initials}')