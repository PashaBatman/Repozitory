from models import Customer, MenuItem, Restaurant
from exceptions import NotEnoughMoneyError, EmptyOrderError


def main():
    pizza = MenuItem("Pizza", 30, 5)
    burger = MenuItem("Burger", 20, 3)
    pasta = MenuItem("Pasta", 25, 4)

    restaurant = Restaurant([pizza, burger, pasta])

    customer = Customer("Ali", 60)

    try:
        order = customer.make_order([pizza, burger])

        restaurant.add_order(order)

        restaurant.process_order(order)

        customer.pay(order)

        restaurant.serve_order(order)

        print("Order completed successfully!")

    except EmptyOrderError as e:
        print(f"Order Error: {e}")

    except NotEnoughMoneyError as e:
        print(f"Payment Error: {e}")

    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()